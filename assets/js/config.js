/* =========================================================
   CONFIGURACIÓN DEL SHOWROOM — Ugarte City Gardens
   Lo único que hay que tocar para cambiar de planilla.
   Cada link es una pestaña de Google Sheets publicada como CSV
   (Archivo › Compartir › Publicar en la web › pestaña › .csv).
   ========================================================= */
window.SHOWROOM_CONFIG = {
  sheet: {
    base: "https://docs.google.com/spreadsheets/d/e/2PACX-1vQWCkeaDU0VmuIulKedKPXPVPgrX9jV7iZAX2i4NCX9lRGch7SdtIGdDoJH2nCfG0hC6rHgQfAQL81J/pub",
    pestañas: {
      unidades:    "1049533963",
      tipologias:  "2067474007",
      superficies: "914990239",
      pisos:       "1692599186",
      proyecto:    "608342405"
    }
  },
  // Copia local que se usa si Google no responde.
  respaldo: "data/respaldo.json",
  // Segundos de espera antes de pasar al respaldo.
  tiempoEspera: 8,

  // Imágenes fijas del sitio. Cuando subas cada grupo, cambiá su false por true.
  //   plantas:  assets/img/plantas/pb.webp, 1-4.webp, 5-6.webp, 7-8.webp, t.webp (ver «plantas» abajo)
  //   fachada:  assets/img/fachada/dia.webp y noche.webp (misma cámara)
  //   renders:  assets/img/tipologias/A/render-1.webp … render-3.webp (A, B, C y D)
  imagenes: { plantas: true, plantas3d: false, fachada: false, renders: false },

  // Plantas pintadas (tools/plantas/preparar.py). Archivo por piso, tamaño en px y punto de cada
  // unidad en porcentaje de la imagen (sale de los rótulos del PDF). Las plantas 3D renderizadas van en
  // assets/img/plantas3d/ con el mismo nombre y el mismo encuadre; se activan con imagenes.plantas3d.
  plantas: {
    archivo: {"PB": "pb", "1": "1-4", "2": "1-4", "3": "1-4", "4": "1-4", "5": "5-6", "6": "5-6", "7": "7-8", "8": "7-8", "T": "t"},
    ancho: 1445, alto: 2600,
    puntos: {"1-01": [21.44, 23.69], "1-02": [41.53, 23.67], "1-03": [64.65, 23.67], "1-04": [86.15, 23.68], "1-05": [21.44, 80.67], "1-06": [41.53, 80.65], "1-07": [64.65, 80.65], "1-08": [86.15, 80.66], "2-01": [21.44, 23.69], "2-02": [41.53, 23.67], "2-03": [64.65, 23.67], "2-04": [86.15, 23.68], "2-05": [21.44, 80.67], "2-06": [41.53, 80.65], "2-07": [64.65, 80.65], "2-08": [86.15, 80.66], "3-01": [21.44, 23.69], "3-02": [41.53, 23.67], "3-03": [64.65, 23.67], "3-04": [86.15, 23.68], "3-05": [21.44, 80.67], "3-06": [41.53, 80.65], "3-07": [64.65, 80.65], "3-08": [86.15, 80.66], "4-01": [21.44, 23.69], "4-02": [41.53, 23.67], "4-03": [64.65, 23.67], "4-04": [86.15, 23.68], "4-05": [21.44, 80.67], "4-06": [41.53, 80.65], "4-07": [64.65, 80.65], "4-08": [86.15, 80.66], "5-01": [15.81, 26.98], "5-02": [42.65, 27.18], "5-03": [57.7, 27.18], "5-04": [84.82, 27.02], "5-05": [14.54, 83.17], "5-06": [42.65, 82.72], "5-07": [57.7, 82.72], "5-08": [85.85, 83.15], "6-01": [15.81, 26.98], "6-02": [42.65, 27.18], "6-03": [57.7, 27.18], "6-04": [84.82, 27.02], "6-05": [14.54, 83.17], "6-06": [42.65, 82.72], "6-07": [57.7, 82.72], "6-08": [85.85, 83.15], "7-01": [15.65, 27.05], "7-02": [51.54, 27.06], "7-03": [86.98, 27.03], "7-04": [15.19, 83.5], "7-05": [50.62, 83.47], "7-06": [86.52, 83.48], "8-01": [15.65, 27.05], "8-02": [51.54, 27.06], "8-03": [86.98, 27.03], "8-04": [15.19, 83.5], "8-05": [50.62, 83.47], "8-06": [86.52, 83.48]}
  },

  // Puntos de amenities en PB y Terraza (posición en % de la planta).
  // Recorridos 360° propios (tour.html). Tipología -> id del tour en data/tours/<id>.json.
  // Si una tipología tiene tour propio, se usa ese; si no, el link de Kuula del Sheet; si no, "Próximamente".
  tours: {
    // A: "tipo-a", B: "tipo-b", C: "tipo-c", D: "tipo-d", amenities: "amenities"
  },

  amenities: {
    PB: [
      { nombre: "SUM · 160 m²", x: 32.41, y: 27.46 },
      { nombre: "Local comercial · 90 m²", x: 24.88, y: 66.17 },
      { nombre: "Hall de acceso", x: 41.0, y: 65.47 }
    ],
    T: [
      { nombre: "Huerta comunitaria", x: 38.11, y: 28.86 },
      { nombre: "Vestuario y baños", x: 22.75, y: 60.22 },
      { nombre: "Solárium y piscina", x: 38.41, y: 67.03 },
      { nombre: "Vestuario y baños", x: 54.21, y: 60.11 }
    ]
  }
};
