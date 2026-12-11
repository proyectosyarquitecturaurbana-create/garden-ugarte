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
  //   plantas:  assets/img/plantas/pb.svg, 1-4.svg, 5-6.svg, 7-8.svg, t.svg (ver «plantas» abajo)
  //             y la planta de cada tipología en assets/img/tipologias/<A|B|C|D>/planta.svg
  //   fachada:  assets/img/fachada/dia.webp y noche.webp (misma cámara)
  //   renders:  assets/img/tipologias/A/render-1.webp … render-3.webp (A, B, C y D)
  imagenes: { plantas: true, plantas3d: false, fachada: false, renders: false },

  // Plantas generales en vector (tools/plantas/preparar.py, desde el PDF «Plantas por tipología»).
  // Archivo por piso, proporción del marco (ancho x alto) y punto de cada unidad en % del marco.
  // Las plantas 3D renderizadas van en assets/img/plantas3d/<archivo>.webp con el mismo encuadre;
  // se activan con imagenes.plantas3d.
  plantas: {
    formato: "svg",
    archivo: {"PB": "pb", "1": "1-4", "2": "1-4", "3": "1-4", "4": "1-4", "5": "5-6", "6": "5-6", "7": "7-8", "8": "7-8", "T": "t"},
    ancho: 444, alto: 698,
    puntos: {"1-01": [14.8, 11.29], "1-02": [37.64, 11.29], "1-03": [62.7, 11.29], "1-04": [86.73, 11.29], "1-05": [14.8, 83.75], "1-06": [37.64, 83.75], "1-07": [62.7, 83.75], "1-08": [86.73, 83.75], "2-01": [14.8, 11.29], "2-02": [37.64, 11.29], "2-03": [62.7, 11.29], "2-04": [86.73, 11.29], "2-05": [14.8, 83.75], "2-06": [37.64, 83.75], "2-07": [62.7, 83.75], "2-08": [86.73, 83.75], "3-01": [14.8, 11.29], "3-02": [37.64, 11.29], "3-03": [62.7, 11.29], "3-04": [86.73, 11.29], "3-05": [14.8, 83.75], "3-06": [37.64, 83.75], "3-07": [62.7, 83.75], "3-08": [86.73, 83.75], "4-01": [14.8, 11.29], "4-02": [37.64, 11.29], "4-03": [62.7, 11.29], "4-04": [86.73, 11.29], "4-05": [14.8, 83.75], "4-06": [37.64, 83.75], "4-07": [62.7, 83.75], "4-08": [86.73, 83.75], "5-01": [11.42, 11.75], "5-02": [42.07, 11.75], "5-03": [58.29, 11.75], "5-04": [88.2, 11.75], "5-05": [11.42, 84.04], "5-06": [42.07, 83.48], "5-07": [58.29, 83.48], "5-08": [88.2, 84.04], "6-01": [11.42, 11.75], "6-02": [42.07, 11.75], "6-03": [58.29, 11.75], "6-04": [88.2, 11.75], "6-05": [11.42, 84.04], "6-06": [42.07, 83.48], "6-07": [58.29, 83.48], "6-08": [88.2, 84.04], "7-01": [11.55, 12.32], "7-02": [50.9, 12.32], "7-03": [89.53, 12.32], "7-04": [10.81, 84.7], "7-05": [49.73, 84.7], "7-06": [89.53, 84.7], "8-01": [11.55, 12.32], "8-02": [50.9, 12.32], "8-03": [89.53, 12.32], "8-04": [10.81, 84.7], "8-05": [49.73, 84.7], "8-06": [89.53, 84.7]}
  },

  // Planta de cada tipología (se ve en la tarjeta, en «Plano» de la unidad y en la ficha).
  // Las unidades que no siguen la planta de su tipología se indican aparte (2 dorm. central, 7° y 8°).
  plantasTipo: {
    tipologia: { A: "tipologias/A/planta.svg", B: "tipologias/B/planta.svg", C: "tipologias/C/planta.svg", D: "tipologias/D/planta.svg" },
    unidad: { "7-02": "tipologias/D/planta-central.svg", "7-05": "tipologias/D/planta-central.svg",
              "8-02": "tipologias/D/planta-central.svg", "8-05": "tipologias/D/planta-central.svg" }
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
