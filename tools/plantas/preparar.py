#!/usr/bin/env python3
"""Pasa el PDF vectorial «Plantas por tipología» a SVG para el sitio, sin rasterizar ni comprimir.

Uso:
  python3 -I tools/plantas/preparar.py "Plantas por tipologia - monocromatico.pdf"

Qué hace:
- Páginas 1–5 (plantas generales PB, 1°–4°, 5°–6°, 7°–8°, terraza) → assets/img/plantas/<piso>.svg,
  todas con el MISMO marco (así al cambiar de piso el edificio no salta).
- Páginas 6–10 (plantas tipo) → assets/img/tipologias/<A|B|C|D>/planta.svg y D/planta-central.svg,
  cada una recortada a su dibujo.
- Saca el blanco de la hoja (afuera del edificio queda transparente) y los títulos/leyendas del PDF
  (el sitio pone los suyos). El dibujo queda 100 % vectorial.
- Si hay Node, lo pasa por svgo (3 decimales de punto tipográfico: no se nota ni con zoom x50)
  para que pese ~6 veces menos.
Si el PDF cambia de diagramación, medir de nuevo los marcos (MARCO y TIPO) y los puntos
de config.plantas.puntos.
"""
import os, re, subprocess, sys, tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = 6  # margen en pt
GENERAL = {1: 'pb', 2: '1-4', 3: '5-6', 4: '7-8', 5: 't'}
MARCO = (81 - M, 104 - M, 513 + M, 790 + M)  # unión de los dibujos de las páginas 1–5, en pt
TIPO = {  # página: (destino, marco del dibujo en pt)
    6: ('tipologias/B/planta.svg', (169, 193, 425, 727)),          # Monoambiente 47 m² (1°–4°)
    7: ('tipologias/C/planta.svg', (165, 189, 431, 731)),          # 1 Dormitorio 60 m² (1°–4°)
    8: ('tipologias/A/planta.svg', (198, 192, 397, 728)),          # Monoambiente 42 m² (5°–6°)
    9: ('tipologias/D/planta.svg', (171, 188, 424, 732)),          # 2 Dormitorios 75 m² lateral (5°–8°)
    10: ('tipologias/D/planta-central.svg', (76, 193, 518, 727)),  # 2 Dormitorios 75 m² central (7°–8°)
}

def pagina(pdf, p, destino, marco, tmp):
    crudo = os.path.join(tmp, f'p{p}.svg')
    subprocess.run(['pdftocairo', '-svg', '-f', str(p), '-l', str(p), pdf, crudo], check=True)
    s = open(crudo, encoding='utf-8').read()
    s, n = re.subn(r'<path[^>]*fill="rgb\(100%, 100%, 100%\)"[^>]*d="M 0\.0078125 0 L 595\.45[^"]*"/>\n', '', s, count=1)
    if n != 1: sys.exit(f'página {p}: no encontré el fondo de la hoja')
    x0, y0, x1, y1 = marco
    # los textos del PDF (títulos, leyendas, «ubicación») quedan fuera del marco: se borran
    s = re.sub(r'<g fill="[^"]*" fill-opacity="1">\n<use xlink:href="#glyph-[^"]*" x="[\d.]+" y="([\d.]+)"/>\n</g>\n',
               lambda m: '' if not (y0 <= float(m.group(1)) <= y1 + 4) else m.group(0), s)
    w, h = x1 - x0, y1 - y0
    s = re.sub(r'<svg ([^>]*?)width="[^"]*" height="[^"]*" viewBox="[^"]*"',
               f'<svg \\1width="{w}" height="{h}" viewBox="{x0} {y0} {w} {h}"', s, count=1)
    dst = os.path.join(RAIZ, 'assets', 'img', destino)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(s)
    return dst

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    pdf = os.path.abspath(sys.argv[1]); hechos = []
    with tempfile.TemporaryDirectory() as tmp:
        for p, nom in GENERAL.items(): hechos.append(pagina(pdf, p, f'plantas/{nom}.svg', MARCO, tmp))
        for p, (dst, (a, b, c, d)) in TIPO.items(): hechos.append(pagina(pdf, p, dst, (a - M, b - M, c + M, d + M), tmp))
    conf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svgo.config.cjs')
    try:
        for f in hechos: subprocess.run(['npx', '--yes', 'svgo@3', '--config', conf, '-q', f, '-o', f], check=True)
    except (OSError, subprocess.CalledProcessError):
        print('Aviso: sin svgo; los SVG quedan sin optimizar (se ven igual, pesan más).')
    for f in hechos: print(f'{os.path.relpath(f, RAIZ)}  {os.path.getsize(f) / 1e3:.0f} KB')

if __name__ == '__main__':
    main()
