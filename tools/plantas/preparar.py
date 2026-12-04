#!/usr/bin/env python3
"""Convierte las plantas pintadas (PDF vectorial, una por archivo) en WebP con fondo transparente
y calcula dónde va el punto de cada unidad, leyendo los rótulos del PDF ("1 Dormitorio", "Monoambiente"...).

Uso:
  python3 tools/plantas/preparar.py --salida assets/img/plantas pb=<PB.pdf> 1-4=<1-4.pdf> 5-6=<5-6.pdf> 7-8=<7-8.pdf> t=<terraza.pdf>

- Todas se recortan con el MISMO marco (unión de los dibujos), así al cambiar de piso el edificio no salta.
- Se quita solo el blanco de afuera del edificio (el que toca el borde); los ambientes blancos quedan.
- Escribe <salida>/plantas.json con el tamaño y la posición (%) de cada rótulo de unidad, por imagen.
"""
import argparse, json, os, re, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw

DPI = int(os.environ.get('PLANTAS_DPI', '700'))
ESC = DPI / 72.0

def render(pdf, tmp):
    base = os.path.join(tmp, 'r')
    subprocess.run(['pdftoppm', '-r', str(DPI), '-png', '-singlefile', pdf, base], check=True)
    return Image.open(base + '.png').convert('RGB')

def palabras(pdf):
    t = subprocess.run(['pdftotext', '-bbox', pdf, '-'], capture_output=True, text=True).stdout
    return [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in
            re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', t)]

def rotulos(W):
    out = []
    for i, (x0, y0, x1, y1, w) in enumerate(W):
        if w.startswith('Monoambiente') or w.startswith('Dormitorio'):
            xs = x0
            if w.startswith('Dormitorio') and i and abs(W[i-1][1] - y0) < 1 and x0 - W[i-1][2] < 6:
                xs = W[i-1][0]; w = W[i-1][4] + ' ' + w
            out.append(dict(t=w, x=(xs + x1) / 2, y=y0))
    return out

def titulo_y(W):
    ys = [y0 for x0, y0, x1, y1, w in W if 'PISO' in w or w in ('PLANTA', 'BAJA')]
    return min(ys) if ys else None

def sin_fondo(img):
    a = np.asarray(img).astype(np.int16)
    mn = a.min(axis=2)
    blanco = ((mn > 236) * 255).astype(np.uint8)
    m = Image.fromarray(blanco, 'L').copy()
    H, W = blanco.shape
    sem = [(x, 0) for x in range(0, W, 40)] + [(x, H-1) for x in range(0, W, 40)] + [(0, y) for y in range(0, H, 40)] + [(W-1, y) for y in range(0, H, 40)]
    for s in sem:
        if m.getpixel(s) == 255: ImageDraw.floodfill(m, s, 128)
    afuera = np.asarray(m) == 128
    # un poco de margen para tomar el borde suavizado de las líneas
    from PIL import ImageFilter
    dil = np.asarray(Image.fromarray(afuera.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(5))) > 0
    rgb = a.astype(np.float32)
    alfa = np.ones((H, W), np.float32)
    # blanco -> transparente (color to alpha) en la zona de afuera
    aa = (255 - rgb).max(axis=2) / 255.0
    aa = np.clip(aa * 1.15, 0, 1)
    alfa[dil] = aa[dil]
    alfa[afuera & (mn > 236)] = 0
    with np.errstate(divide='ignore', invalid='ignore'):
        nuevo = np.where(alfa[..., None] > 0, (rgb - 255 * (1 - alfa[..., None])) / alfa[..., None], 0)
    rgb = np.where(dil[..., None], nuevo, rgb)
    out = np.dstack([np.clip(rgb, 0, 255), alfa * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--salida', required=True)
    ap.add_argument('--margen', type=float, default=10, help='margen en puntos alrededor del dibujo')
    ap.add_argument('--alto', type=int, default=5200, help='alto final en px (5200 alcanza para zoom x5 nítido)')
    ap.add_argument('--calidad', type=int, default=92)
    ap.add_argument('pares', nargs='+')
    a = ap.parse_args()
    os.makedirs(a.salida, exist_ok=True)
    datos = {}
    with tempfile.TemporaryDirectory() as tmp:
        for par in a.pares:
            nom, pdf = par.split('=', 1)
            img = render(pdf, tmp); W = palabras(pdf)
            ty = titulo_y(W)
            d_ = ImageDraw.Draw(img)
            for x0_, y0_, x1_, y1_, w_ in W:
                if 'PISO' in w_ or w_ in ('PLANTA', 'BAJA') or '°' in w_:
                    d_.rectangle([(x0_ - 2) * ESC, (y0_ - 2) * ESC, (x1_ + 2) * ESC, (y1_ + 2) * ESC], fill='white')
            g = np.asarray(img).min(axis=2) < 236
            if ty: g[int((ty - 3) * ESC):, :] = False   # sin el rótulo del piso
            ys, xs = np.where(g)
            datos[nom] = dict(img=img, bbox=(xs.min(), ys.min(), xs.max(), ys.max()), rot=rotulos(W))
    # marco común
    x0 = min(d['bbox'][0] for d in datos.values()); y0 = min(d['bbox'][1] for d in datos.values())
    x1 = max(d['bbox'][2] for d in datos.values()); y1 = max(d['bbox'][3] for d in datos.values())
    m = int(a.margen * ESC); x0 -= m; y0 -= m; x1 += m; y1 += m
    cw, ch = x1 - x0, y1 - y0
    esc = a.alto / ch; fw, fh = round(cw * esc), a.alto
    meta = dict(ancho=fw, alto=fh, imagenes={})
    for nom, d in datos.items():
        rec = d['img'].crop((x0, y0, x1, y1))
        t = sin_fondo(rec).resize((fw, fh), Image.LANCZOS)
        p = os.path.join(a.salida, nom + '.webp')
        t.save(p, 'WEBP', quality=a.calidad, method=6, alpha_quality=100)
        rot = [dict(t=r['t'], x=round((r['x'] * ESC - x0) / cw * 100, 2), y=round((r['y'] * ESC - y0) / ch * 100, 2)) for r in d['rot']]
        meta['imagenes'][nom] = rot
        print(f'{nom}: {fw}x{fh}  {os.path.getsize(p)/1e3:.0f} KB  {len(rot)} unidades')
    json.dump(meta, open(os.path.join(a.salida, 'plantas.json'), 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
