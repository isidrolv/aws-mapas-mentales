#!/usr/bin/env python3
"""Valida todos los mapas de la colección y recompila sus HTML.

Uso, desde la raíz del proyecto:

    python tools/validate_maps.py

Comprueba estructura (3 ramas, etiquetas, colores, subramas y detalles), longitudes,
duplicados y emojis; además ejecuta el builder del skill y exige que no haya ERROR ni AVISO.
"""

import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from categorias import ROOT, SPOT_SLUG, all_slugs, check_complete, spec_path  # noqa: E402

BUILD = (pathlib.Path.home() / ".claude" / "skills" / "infografia-mapa-mental"
         / "scripts" / "build_mindmap.py")
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF]")


def main():
    faltan = check_complete()
    if faltan:
        print(f"ARCHIVOS QUE FALTAN ({len(faltan)}):")
        for f in faltan:
            print(" -", f)
        sys.exit(1)

    problemas = []
    for slug in all_slugs():
        path = spec_path(slug)
        if not path.exists():
            continue
        spec = json.loads(path.read_text(encoding="utf-8"))
        errs = []
        if not spec.get("title", "").strip():
            errs.append("sin title")
        sub = spec.get("subtitle", "")
        if not sub.strip() or (slug != SPOT_SLUG and not sub.startswith("Ancla mental:")):
            errs.append("subtitle sin 'Ancla mental:'")
        if not spec.get("footer", "").strip():
            errs.append("sin footer")
        branches = spec.get("branches", [])
        if [b.get("label") for b in branches] != ["Propiedades", "Ventajas", "Desventajas"]:
            errs.append("ramas inesperadas")
        if [b.get("color") for b in branches] != ["blue", "green", "red"]:
            errs.append("colores inesperados")
        leaves_all = []
        for b in branches:
            groups = b.get("groups", [])
            if not 3 <= len(groups) <= 5:
                errs.append(f"'{b.get('label')}': {len(groups)} subramas (fuera de 3-5)")
            for g in groups:
                leaves = g.get("leaves", [])
                if not 2 <= len(leaves) <= 4:
                    errs.append(f"'{g.get('label')}': {len(leaves)} detalles (fuera de 2-4)")
                for leaf in leaves:
                    leaves_all.append(leaf)
                    if len(leaf) > 70:
                        errs.append(f"detalle de {len(leaf)} caracteres")
                    if EMOJI.search(leaf):
                        errs.append("emoji en un detalle")
        if not 24 <= len(leaves_all) <= 36:
            errs.append(f"{len(leaves_all)} detalles totales (fuera de 24-36)")
        dups = {x for x in leaves_all if leaves_all.count(x) > 1}
        if dups:
            errs.append(f"detalles duplicados: {sorted(dups)[:3]}")
        proc = subprocess.run([sys.executable, BUILD, str(path), "-o", str(ROOT / f"{slug}.html")],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        out = (proc.stdout + proc.stderr).strip()
        if proc.returncode != 0 or "ERROR" in out or "AVISO" in out:
            errs.append("build: " + out.replace("\n", " | "))
        if errs:
            problemas.append(f"{slug}: " + "; ".join(errs))

    print(f"Mapas en el catálogo: {len(all_slugs())}")
    if problemas:
        print(f"PROBLEMAS ({len(problemas)}):")
        for p in problemas:
            print(" -", p)
        sys.exit(1)
    print("Sin problemas de estructura ni avisos de build.")


if __name__ == "__main__":
    main()
