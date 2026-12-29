#!/usr/bin/env python3
"""Genera la documentación Markdown (docs/) y mkdocs.yml a partir de los JSON.

Uso, desde la raíz del proyecto:

    python tools/gen_docs.py

Requiere la colección completa: cada mapa con <slug>.json + <slug>.html + <slug>.png.
Los .md se versionan; las copias de PNG y HTML dentro de docs/ se regeneran aquí
y están en .gitignore.
"""

import html
import json
import pathlib
import re
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from categorias import CATS, REPO, ROOT, SPOT_SLUG, check_complete, load_spec, spec_path  # noqa: E402

DOCS = ROOT / "docs"
SITE_URL = f"https://isidrolv.github.io/{REPO}/"


def q(text):
    """Cadena segura para YAML."""
    return json.dumps(text, ensure_ascii=False)


def markdown_text(text):
    """Representa texto de los mapas literalmente, sin interpretar Markdown o HTML."""
    escaped = html.escape(str(text), quote=False)
    return re.sub(r"([\\`*_{}\[\]])", r"\\\1", escaped)


def map_page(slug, spec):
    title = markdown_text(spec["title"])
    footer = re.sub(r"^Fuentes:\s*", "", spec.get("footer", "")).strip()
    out = [f"# {title}", ""]
    if spec.get("subtitle"):
        out += [f"> {markdown_text(spec['subtitle'])}", ""]
    out += [
        f"![Mapa mental de {title}](../mapas/{slug}.png)",
        "",
        f"[Abrir el mapa interactivo (HTML)](../mapas/{slug}.html){{ .md-button }}",
        "",
    ]
    for branch in spec["branches"]:
        out += [f"## {markdown_text(branch['label'])}", ""]
        for group in branch["groups"]:
            out += [f"### {markdown_text(group['label'])}", ""]
            out += [f"- {markdown_text(leaf)}" for leaf in group["leaves"]]
            out += [""]
    if footer:
        out += ["## Fuentes", "", markdown_text(footer), ""]
    return "\n".join(out)


def cat_page(nombre, items):
    out = [f"# {nombre}", "", f"{len(items)} mapas en esta categoría.", ""]
    for slug, spec in items:
        sub = markdown_text(spec.get("subtitle", ""))
        title = markdown_text(spec["title"])
        out += [f"- [{title}]({slug}.md)" + (f" — {sub}" if sub else "")]
    return "\n".join(out) + "\n"


def home(cats):
    total = sum(len(items) for _, _, items in cats)
    out = [
        "# Mapas mentales de AWS",
        "",
        "Colección de infografías con estilo dibujado a mano (un cuaderno de campo) sobre",
        "servicios de AWS. Cada mapa resume **propiedades, ventajas y desventajas** en tres",
        "niveles (ramas, subramas y detalles), incluye un ancla mental para recordar la idea",
        "clave y cita las fuentes oficiales al pie.",
        "",
        f"**{total} mapas** en {len(cats)} categorías. Todos los textos están en español.",
        "",
        "## Cómo leer un mapa",
        "",
        "- Azul = Propiedades, verde = Ventajas, rojo = Desventajas.",
        "- El PNG es la versión para compartir; el HTML es el mapa interactivo con zoom.",
        "- Las fuentes de cada mapa aparecen al pie; consulta AWS para datos actualizados.",
        "- La [guía CLF-C02 de AWS](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/clf-02-in-scope-services.html) presenta una lista no exhaustiva, sujeta a cambios.",
        "",
        "## Categorías",
        "",
        "| Categoría | Mapas |",
        "| --- | --- |",
    ]
    for cat_id, nombre, items in cats:
        out += [f"| [{nombre}]({cat_id}/index.md) | {len(items)} |"]
    out += [
        "",
        "## Sobre esta documentación",
        "",
        "Estas páginas se generan con `python tools/gen_docs.py` a partir del JSON de cada",
        "mapa (la fuente de verdad del contenido). Si cambias un mapa, regenera la",
        "documentación y vuelve a compilar con `mkdocs build`.",
        "",
    ]
    return "\n".join(out)


def mkdocs_yml(cats):
    lines = [
        f"site_name: {q('Mapas mentales de AWS')}",
        f"site_description: {q('Infografías handwritten de servicios de AWS: propiedades, ventajas y desventajas con fuentes oficiales.')}",
        f"site_url: {SITE_URL}",
        "theme:",
        "  name: material",
        "  language: es",
        "  features:",
        "    - navigation.indexes",
        "    - navigation.top",
        "    - content.code.copy",
        "    - search.suggest",
        "  palette:",
        "    - media: \"(prefers-color-scheme: light)\"",
        "      scheme: default",
        "      primary: indigo",
        "      accent: amber",
        "      toggle:",
        "        icon: material/weather-night",
        f"        name: {q('Cambiar a modo oscuro')}",
        "    - media: \"(prefers-color-scheme: dark)\"",
        "      scheme: slate",
        "      primary: indigo",
        "      accent: amber",
        "      toggle:",
        "        icon: material/weather-sunny",
        f"        name: {q('Cambiar a modo claro')}",
        "plugins:",
        "  - search:",
        "      lang: es",
        "markdown_extensions:",
        "  - admonition",
        "  - attr_list",
        "  - md_in_html",
        "  - tables",
        "  - toc:",
        "      permalink: true",
        "nav:",
        "  - Inicio: index.md",
    ]
    for cat_id, nombre, items in cats:
        lines += [f"  - {q(nombre)}:", f"      - {cat_id}/index.md"]
        for slug, spec in items:
            lines += [f"      - {q(spec['title'])}: {cat_id}/{slug}.md"]
    return "\n".join(lines) + "\n"


def main():
    faltan = check_complete()
    if faltan:
        sys.exit("Faltan archivos de la colección:\n  " + "\n  ".join(faltan))

    # Conserva una copia versionable cuando la fuente de Spot vive en el skill.
    if any(SPOT_SLUG in slugs for _, _, _, slugs in CATS):
        source = spec_path(SPOT_SLUG)
        snapshot = ROOT / "sources" / f"{SPOT_SLUG}.json"
        if source.resolve() != snapshot.resolve():
            snapshot.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, snapshot)

    # Nunca se elimina docs/: puede contener documentos ajenos al generador.
    (DOCS / "mapas").mkdir(parents=True, exist_ok=True)

    cats = []
    for cat_id, nombre, _corto, slugs in CATS:
        items = []
        for slug in slugs:
            spec = load_spec(slug)
            items.append((slug, spec))
            (DOCS / cat_id).mkdir(exist_ok=True)
            (DOCS / cat_id / f"{slug}.md").write_text(map_page(slug, spec), encoding="utf-8")
            # El HTML original descarga su PNG desde el mismo directorio.
            shutil.copy2(ROOT / f"{slug}.png", DOCS / "mapas" / f"{slug}.png")
            shutil.copy2(ROOT / f"{slug}.html", DOCS / "mapas" / f"{slug}.html")
        (DOCS / cat_id / "index.md").write_text(cat_page(nombre, items), encoding="utf-8")
        cats.append((cat_id, nombre, items))

    (DOCS / "index.md").write_text(home(cats), encoding="utf-8")
    (DOCS / "mapas" / "index.html").write_text(
        '<!doctype html><html lang="es"><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0; url=../">'
        '<title>Volver al índice</title><a href="../">Volver al índice</a></html>',
        encoding="utf-8",
    )
    (ROOT / "mkdocs.yml").write_text(mkdocs_yml(cats), encoding="utf-8")

    total = sum(len(items) for _, _, items in cats)
    print(f"OK: {total} páginas en {len(cats)} categorías + docs/index.md + mkdocs.yml")


if __name__ == "__main__":
    main()
