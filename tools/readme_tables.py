#!/usr/bin/env python3
"""Regenera las tablas del README (una por categoría) desde los JSON.

Uso, desde la raíz del proyecto:

    python tools/readme_tables.py
"""

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from categorias import CATS, ROOT, SPOT_SLUG, check_complete, load_spec  # noqa: E402

README = ROOT / "README.md"
BULLET = "- El **HTML** es autocontenido"


def main():
    faltan = check_complete()
    if faltan:
        sys.exit("Faltan archivos de la colección:\n  " + "\n  ".join(faltan))

    lineas = []
    total = 0
    for _cat_id, nombre, _corto, slugs in CATS:
        lineas += [f"\n### {nombre} ({len(slugs)})\n",
                   "| Mapa | HTML | PNG | JSON (contenido) | Estructura |",
                   "| --- | --- | --- | --- | --- |"]
        for slug in slugs:
            spec = load_spec(slug)
            b = len(spec["branches"])
            s = sum(len(x["groups"]) for x in spec["branches"])
            d = sum(len(g["leaves"]) for x in spec["branches"] for g in x["groups"])
            jsonc = "No está en esta carpeta (ver abajo)" if slug == SPOT_SLUG else f"`{slug}.json`"
            lineas.append(f"| {spec['title']} | `{slug}.html` | `{slug}.png` | {jsonc} | "
                          f"{b} ramas, {s} subramas, {d} detalles |")
            total += 1
    bloque = "\n".join(lineas).strip("\n")

    texto = README.read_text(encoding="utf-8")
    inicio = texto.index("### ") if "### " in texto else texto.index(BULLET)
    fin = texto.index(BULLET)
    nuevo = texto[:inicio] + bloque + "\n\n" + texto[fin:]
    nuevo = re.sub(r"\*\*\d+ mapas\*\* en \d+ categorías:",
                   f"**{total} mapas** en {len(CATS)} categorías:", nuevo)
    README.write_text(nuevo, encoding="utf-8")
    print(f"OK: README con {total} mapas en {len(CATS)} categorías")


if __name__ == "__main__":
    main()
