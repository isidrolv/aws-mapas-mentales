#!/usr/bin/env python3
"""Regenera index.html (acordeón por categorías + carrusel de fichas) desde los JSON/PNG.

Uso, desde la raíz del proyecto:

    python tools/build_index.py

Requiere la colección completa. Conserva el CSS y el JS del índice: solo
sustituye el bloque <main class="categorias"> y la meta descripción.
"""

import html
import pathlib
import re
import struct
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from categorias import CATS, ROOT, SPOT_SLUG, check_complete, load_spec  # noqa: E402

INDEX = ROOT / "index.html"

ICONS = {
    "computo": """<rect x="4" y="4" width="16" height="7" rx="1.5"/>
              <circle cx="7.5" cy="7.5" r="1" fill="currentColor" stroke="none"/>
              <path d="M12 7.5h5"/>
              <rect x="4" y="14" width="16" height="7" rx="1.5"/>
              <circle cx="7.5" cy="17.5" r="1" fill="currentColor" stroke="none"/>
              <path d="M12 17.5h5"/>""",
    "redes": """<circle cx="12" cy="5.5" r="3"/>
              <circle cx="5" cy="18" r="3"/>
              <circle cx="19" cy="18" r="3"/>
              <path d="M10.7 8.1 6.6 15.4"/>
              <path d="M13.3 8.1l4.1 7.3"/>""",
    "almacenamiento": """<rect x="4" y="4.5" width="16" height="4.5" rx="1.4"/>
              <path d="M5.5 9v8.5a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2V9"/>
              <path d="M9.5 13.2h5"/>""",
    "bases-datos": """<ellipse cx="12" cy="6" rx="7" ry="3"/>
              <path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6"/>
              <path d="M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>""",
    "integracion": """<rect x="3.5" y="5.5" width="17" height="13" rx="2"/>
              <path d="M4.5 7.5 12 12.8l7.5-5.3"/>""",
    "migracion": """<path d="M4 9h14.5l-4-4"/>
              <path d="M20 15H5.5l4 4"/>""",
    "seguridad": """<path d="M12 3l7.5 2.8v6c0 4.6-3.2 7.6-7.5 9.2C7.7 19.4 4.5 16.4 4.5 11.8v-6L12 3z"/>
              <path d="M8.8 12l2.4 2.4 4.4-4.6"/>""",
    "administracion": """<rect x="5.5" y="4.5" width="13" height="17" rx="2"/>
              <rect x="9" y="2.8" width="6" height="3.4" rx="1.4"/>
              <path d="M9 10.5h6M9 14h6M9 17.5h3.5"/>""",
    "finanzas": """<rect x="3" y="7" width="18" height="10" rx="2"/>
              <circle cx="12" cy="12" r="2.4"/>
              <path d="M5.5 12h.01M18.5 12h.01"/>""",
    "herramientas": """<path d="M8.5 7 4 12l4.5 5"/>
              <path d="M15.5 7 20 12l-4.5 5"/>
              <path d="M13.4 5.5l-2.8 13"/>""",
    "ia": """<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/>
              <circle cx="18.5" cy="17.5" r="1.4"/>
              <circle cx="5.5" cy="18.5" r="1.1"/>""",
    "iot": """<rect x="7" y="7" width="10" height="10" rx="1.5"/>
              <path d="M10 3.5v3.5M14 3.5v3.5M10 17v3.5M14 17v3.5M3.5 10H7M3.5 14H7M17 10h3.5M17 14h3.5"/>""",
    "negocio": """<path d="M4.5 13.5v-2a7.5 7.5 0 0 1 15 0v2"/>
              <rect x="3.5" y="13" width="4" height="5.5" rx="1.5"/>
              <rect x="16.5" y="13" width="4" height="5.5" rx="1.5"/>
              <path d="M19.5 18.5c0 1.5-2.2 2.3-7.5 2.3"/>""",
}

FLECHA = """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <path d="{d}"/>
                </svg>"""
CHEVRON = """<svg class="cat-flecha" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M7 9.5l5 5 5-5"/>
          </svg>"""


def png_info(path):
    with open(path, "rb") as fh:
        w, h = struct.unpack(">II", fh.read(24)[16:24])
    mb = f"{path.stat().st_size / (1024 * 1024):.2f}".replace(".", ",")
    return w, h, mb


def main():
    faltan = check_complete()
    if faltan:
        sys.exit("Faltan archivos de la colección:\n  " + "\n  ".join(faltan))

    src = INDEX.read_text(encoding="utf-8")
    old_anclas = {}
    for m in re.finditer(r'<article\b.*?href="([^"]+)\.html".*?<p class="ancla">(.*?)</p>', src, re.S):
        old_anclas[m.group(1)] = html.unescape(re.sub(r"\s+", " ", m.group(2)).strip())

    secciones = []
    for idx, (cat_id, nombre, corto, slugs) in enumerate(CATS):
        abierta = idx == 0
        n = len(slugs)
        articulos = []
        for i, slug in enumerate(slugs, 1):
            spec = load_spec(slug)
            title = html.escape(spec["title"])
            ancla = old_anclas.get(slug) or spec.get("subtitle", "")
            ancla = html.escape(re.sub(r"^Ancla mental:\s*", "", ancla))
            ramas = len(spec["branches"])
            subramas = sum(len(b["groups"]) for b in spec["branches"])
            detalles = sum(len(g["leaves"]) for b in spec["branches"] for g in b["groups"])
            w, h, mb = png_info(ROOT / f"{slug}.png")
            json_link = "" if slug == SPOT_SLUG else f"""
                      <a class="descarga" href="{slug}.json" download
                         title="Contenido editable del mapa">JSON</a>"""
            articulos.append(f"""
                <article role="group" aria-roledescription="ficha" aria-label="Ficha {i} de {n}: {title}">
                  <img src="{slug}.png" alt="Vista previa del mapa mental de {title}" loading="lazy">
                  <div class="cuerpo">
                    <h3><a class="principal" href="{slug}.html">{title}</a></h3>
                    <p class="ancla">{ancla}</p>
                    <p class="meta">{ramas} ramas · {subramas} subramas · {detalles} detalles</p>
                    <div class="enlaces">
                      <a class="boton" href="{slug}.html">Abrir mapa</a>
                      <a class="descarga" href="{slug}.png" download
                         title="PNG · {w}×{h} px · {mb} MB">Descargar PNG</a>{json_link}
                    </div>
                  </div>
                </article>""")

        secciones.append(f"""    <!-- ==================== {nombre} ==================== -->
    <section class="categoria{' abierta' if abierta else ''}" id="cat-{cat_id}">
      <h2 class="cat-titulo">
        <button class="cat-btn" id="btn-{cat_id}" aria-expanded="{'true' if abierta else 'false'}" aria-controls="panel-{cat_id}" type="button">
          <span class="globo" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              {ICONS[cat_id]}
            </svg>
          </span>
          <span class="cat-nombre">{nombre}</span>
          <span class="cat-chip">{n} mapas</span>
          {CHEVRON}
        </button>
      </h2>
      <div class="panel{' abierto' if abierta else ''}" id="panel-{cat_id}" role="region" aria-labelledby="btn-{cat_id}">
        <div class="panel-inner">
          <div class="panel-zona">
            <div class="carrusel" role="group" aria-roledescription="carrusel" aria-label="Fichas de la categoría {nombre}">
              <button class="flecha flecha-atras" type="button" aria-label="Ficha anterior de {corto}">
                {FLECHA.format(d="M14.5 6.5 8 12l6.5 5.5")}
              </button>
              <div class="pista" tabindex="0" aria-label="Mapas de {nombre}, lista deslizante">
{''.join(articulos)}

              </div>
              <button class="flecha flecha-adelante" type="button" aria-label="Ficha siguiente de {corto}">
                {FLECHA.format(d="M9.5 6.5 16 12l-6.5 5.5")}
              </button>
            </div>
            <div class="huellas">
              <span class="puntos" aria-hidden="true"></span>
              <span class="contador" aria-live="polite">1 / {n}</span>
            </div>
          </div>
        </div>
      </div>
    </section>""")

    main_nuevo = '  <main class="categorias">\n' + "\n\n".join(secciones) + "\n  </main>"
    nuevo, count = re.subn(r'  <main class="categorias">.*?\n  </main>', lambda _: main_nuevo, src, flags=re.S)
    if count != 1:
        sys.exit("No encontré el bloque <main class='categorias'> en index.html")
    nuevo = re.sub(
        r'<meta name="description" content="[^"]*">',
        '<meta name="description" content="Mapas mentales handwritten de servicios de AWS, agrupados por categoría: cómputo, redes, almacenamiento, bases de datos, integración, migración, seguridad, administración, facturación y soporte, herramientas de desarrollador, IA, IoT y aplicaciones de negocio.">',
        nuevo,
    )
    INDEX.write_text(nuevo, encoding="utf-8")
    print(f"OK: index.html con {sum(len(s) for _, _, _, s in CATS)} fichas en {len(CATS)} categorías")


if __name__ == "__main__":
    main()
