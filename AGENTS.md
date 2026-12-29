# AGENTS.md

Handwritten mind-map infographics (HTML and PNG), plus a MkDocs site with one Markdown page per map. Map text is in Spanish, like the existing maps.

The collection has a small unittest suite and is intended for publication with MkDocs.

## Sources of truth

- `<slug>.json` holds each map's content. `<slug>.html` and `<slug>.png` are generated from it. To change a map, edit its JSON, then rebuild the HTML and the PNG. Don't hand-edit the HTML or PNG.
- `aws-transit-gateway.json` is in this folder. The EC2 Spot source is the skill example at `~/.claude/skills/infografia-mapa-mental/examples/ec2-spot-instances.json`; edit it there. `sources/ec2-spot-instances.json` is a generated fallback for documentation builds on other machines.
- The template, validator, and PNG exporter are in `~/.claude/skills/infografia-mapa-mental/`. The build reads its template from there, so that folder must exist. Read its `SKILL.md` before changing content or layout.

## Commands

Run from this folder:

```powershell
python "$HOME/.claude/skills/infografia-mapa-mental/scripts/build_mindmap.py" aws-transit-gateway.json -o aws-transit-gateway.html
python "$HOME/.claude/skills/infografia-mapa-mental/scripts/export_png.py" aws-transit-gateway.html -o aws-transit-gateway.png
```

- `build_mindmap.py` prints `ERROR:` lines and exits with code 1 on an invalid spec. Fix them before exporting.
- `export_png.py` needs Chrome or Edge installed and internet for the Google Fonts. Without internet, the text falls back to a generic cursive font.
- Review the regenerated PNG with the read tool before reporting. With three branches, two share a side and that side is taller. That's expected: don't cut content to even it out unless the taller side is more than twice the other.

## Collection tooling (`tools/`)

`tools/categorias.py` is the single catalogue of categories and slugs. After adding a map (or after any content change that affects the index, the README or the site), run from this folder:

```powershell
python tools/validate_maps.py     # validates every JSON and rebuilds every HTML; exits 1 on problems
python tools/build_index.py       # regenerates index.html (accordion + carousels)
python tools/readme_tables.py     # regenerates the README tables and the map count
python tools/gen_docs.py          # regenerates docs/ (one .md per map) and mkdocs.yml
python -m mkdocs build --strict  # compiles the site into site/
python -m mkdocs gh-deploy       # publishes to GitHub Pages (gh-pages branch)
python -m unittest discover -s tests -v
```

- These scripts refuse to run if any catalogued map is missing its `.json`, `.html` or `.png`.
- The `.md` files under `docs/` are generated from the JSONs: edit the JSON, never the Markdown. `docs/mapas/` holds regenerated copies and is git-ignored.
- The planned deployment builds from `main` and publishes the compiled site to `gh-pages`.

## Conventions

- Each map has `.json`, `.html`, and `.png` files with the same lowercase kebab-case slug.
- Content limits (counts per level, text length) are in the skill's `SKILL.md`. Follow them.
- Every technical claim must come from official documentation; leave out anything you can't verify. Put the sources in the `footer` field.
- Don't state an SLA for EC2 Spot Instances. The AWS SLA page doesn't mention Spot.
