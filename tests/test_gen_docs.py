"""Pruebas del generador de documentación sin tocar la colección real."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import categorias
import build_index
import gen_docs
import validate_maps


def valid_spec(title):
    return {
        "title": title,
        "subtitle": "Ancla mental: ejemplo",
        "footer": "Fuentes oficiales",
        "branches": [
            {"label": label, "color": color, "groups": [
                {"label": f"Grupo {group}", "leaves": [
                    f"Detalle {label} {group} primero",
                    f"Detalle {label} {group} segundo",
                ]} for group in range(4)
            ]}
            for label, color in [("Propiedades", "blue"),
                                 ("Ventajas", "green"),
                                 ("Desventajas", "red")]
        ],
    }


class DocumentationGeneratorTests(unittest.TestCase):
    def test_generated_site_configuration_uses_zensical_classic_and_spanish_search(self):
        cats = [("computo", "Cómputo", [("ejemplo", {"title": "Servicio: ejemplo"})])]
        config = yaml.safe_load(gen_docs.mkdocs_yml(cats))
        self.assertEqual(config["theme"].get("variant"), "classic")
        self.assertNotEqual(config["theme"].get("name"), "material")
        self.assertEqual(config["theme"]["language"], "es")
        self.assertIn("search", config["plugins"])
        self.assertEqual(config["nav"][1]["Cómputo"][1],
                         {"Servicio: ejemplo": "computo/ejemplo.md"})

    def test_generated_site_builds_with_zensical_and_indexes_spanish_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ejemplo.png").write_bytes(b"png de prueba")
            (root / "ejemplo.html").write_text("Mapa interactivo", encoding="utf-8")
            spec = valid_spec("Servicio de ejemplo")
            catalog = [("pruebas", "Pruebas", "Pruebas", ["ejemplo"])]
            with (
                patch.object(gen_docs, "ROOT", root),
                patch.object(gen_docs, "DOCS", root / "docs"),
                patch.object(gen_docs, "CATS", catalog),
                patch.object(gen_docs, "check_complete", return_value=[]),
                patch.object(gen_docs, "load_spec", return_value=spec),
            ):
                gen_docs.main()
            built = subprocess.run(
                [sys.executable, "-m", "zensical", "build", "--strict"],
                cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
            )
            self.assertEqual(built.returncode, 0, built.stdout + built.stderr)
            page = (root / "site" / "pruebas" / "ejemplo" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Detalle Propiedades 0 primero", page)
            self.assertIn("../../mapas/ejemplo.png", page)
            index = json.loads((root / "site" / "search.json").read_text(encoding="utf-8"))
            self.assertEqual(index["config"]["lang"], ["es"])
            self.assertTrue(any(item["title"] == "Servicio de ejemplo" for item in index["items"]))
            self.assertEqual((root / "site" / "mapas" / "ejemplo.png").read_bytes(), b"png de prueba")

    def test_existing_unmanaged_docs_are_preserved_and_assets_work_together(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            docs.mkdir()
            notes = docs / "notas-propias.md"
            notes.write_text("Conservar estas notas", encoding="utf-8")
            (root / "ejemplo.png").write_bytes(b"png de prueba")
            (root / "ejemplo.html").write_text(
                '<a href="index.html">Índice</a>', encoding="utf-8"
            )
            spec = {
                "title": "Servicio de ejemplo",
                "subtitle": "Ancla mental: ejemplo",
                "footer": "Fuentes: documentación oficial",
                "branches": [
                    {"label": "Propiedades", "groups": [
                        {"label": "Capacidad", "leaves": ["Dato de ejemplo"]}
                    ]}
                ],
            }
            catalog = [("pruebas", "Pruebas", "Pruebas", ["ejemplo"])]
            with (
                patch.object(gen_docs, "ROOT", root),
                patch.object(gen_docs, "DOCS", docs),
                patch.object(gen_docs, "CATS", catalog),
                patch.object(gen_docs, "check_complete", return_value=[]),
                patch.object(gen_docs, "load_spec", return_value=spec),
            ):
                gen_docs.main()

            self.assertTrue(notes.exists(), "El generador eliminó una nota ajena")
            self.assertEqual(notes.read_text(encoding="utf-8"), "Conservar estas notas")
            page = (docs / "pruebas" / "ejemplo.md").read_text(encoding="utf-8")
            self.assertIn("## Propiedades", page)
            self.assertIn("- Dato de ejemplo", page)
            self.assertIn("../mapas/ejemplo.png", page)
            self.assertEqual((docs / "mapas" / "ejemplo.png").read_bytes(), b"png de prueba")
            self.assertTrue((docs / "mapas" / "ejemplo.html").is_file())
            self.assertTrue((docs / "mapas" / "index.html").is_file())

    def test_markdown_preserves_literal_content_with_markup_characters(self):
        spec = {
            "title": "Datos < 5",
            "subtitle": "Ancla mental: A & B",
            "footer": "Fuentes: documentación oficial",
            "branches": [{"label": "Propiedades", "groups": [
                {"label": "Capacidad", "leaves": ["Valor < 5 y *literal*"]}
            ]}],
        }
        page = gen_docs.map_page("ejemplo", spec)
        self.assertIn("&lt; 5", page)
        self.assertIn("A &amp; B", page)
        self.assertIn(r"\*literal\*", page)

    def test_spot_source_falls_back_to_portable_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            snapshot = root / "sources" / "ec2-spot-instances.json"
            snapshot.parent.mkdir()
            snapshot.write_text(json.dumps({"title": "Spot"}), encoding="utf-8")
            with (
                patch.object(categorias, "ROOT", root),
                patch.object(categorias, "SPOT_JSON", root / "missing.json"),
            ):
                self.assertEqual(categorias.spec_path("ec2-spot-instances"), snapshot)

    def test_docs_refresh_the_portable_spot_snapshot_from_the_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            external = root / "skill" / "spot.json"
            external.parent.mkdir()
            spec = valid_spec("Spot")
            external.write_text(json.dumps(spec), encoding="utf-8")
            (root / "ec2-spot-instances.png").write_bytes(b"png")
            (root / "ec2-spot-instances.html").write_text("html", encoding="utf-8")
            catalog = [("computo", "Cómputo", "Cómputo", ["ec2-spot-instances"])]
            with (
                patch.object(categorias, "ROOT", root),
                patch.object(categorias, "SPOT_JSON", external),
                patch.object(gen_docs, "ROOT", root),
                patch.object(gen_docs, "DOCS", root / "docs"),
                patch.object(gen_docs, "CATS", catalog),
                patch.object(gen_docs, "check_complete", return_value=[]),
            ):
                gen_docs.main()
            snapshot = root / "sources" / "ec2-spot-instances.json"
            self.assertTrue(snapshot.exists(), "Falta la copia portable")
            self.assertEqual(json.loads(snapshot.read_text(encoding="utf-8")), spec)

    def test_collection_validation_includes_spot_source_outside_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            snapshot = root / "sources" / "ec2-spot-instances.json"
            snapshot.parent.mkdir()
            snapshot.write_text(json.dumps(valid_spec("Spot")), encoding="utf-8")
            builder = root / "build_mindmap.py"
            builder.write_text(
                "import json, pathlib, sys\n"
                "spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))\n"
                "pathlib.Path(sys.argv[3]).write_text(spec['title'], encoding='utf-8')\n"
                "print('OK')\n",
                encoding="utf-8",
            )
            with (
                patch.object(categorias, "ROOT", root),
                patch.object(categorias, "SPOT_JSON", root / "missing.json"),
                patch.object(validate_maps, "ROOT", root),
                patch.object(validate_maps, "BUILD", builder),
                patch.object(validate_maps, "all_slugs", return_value=["ec2-spot-instances"]),
                patch.object(validate_maps, "check_complete", return_value=[]),
            ):
                validate_maps.main()
            self.assertTrue((root / "ec2-spot-instances.html").exists())

    def test_missing_assets_abort_validation_before_rebuilding_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            original = root / "ejemplo.html"
            original.write_text("NO MODIFICAR", encoding="utf-8")
            (root / "ejemplo.json").write_text(json.dumps(valid_spec("Ejemplo")), encoding="utf-8")
            with (
                patch.object(validate_maps, "ROOT", root),
                patch.object(validate_maps, "all_slugs", return_value=["ejemplo"]),
                patch.object(validate_maps, "check_complete", return_value=["otro.png"]),
                self.assertRaises(SystemExit),
            ):
                validate_maps.main()
            self.assertEqual(original.read_text(encoding="utf-8"), "NO MODIFICAR")

    def test_index_regeneration_does_not_double_escape_existing_anchors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            index = root / "index.html"
            index.write_text(
                '  <main class="categorias">\n<article><a href="ejemplo.html">Ejemplo</a>'
                '<p class="ancla">A &amp; B</p></article>\n  </main>',
                encoding="utf-8",
            )
            (root / "ejemplo.png").write_bytes(b"0123456789abcdef" + b"\x00\x00\x00\x01" * 2)
            with (
                patch.object(build_index, "ROOT", root),
                patch.object(build_index, "INDEX", index),
                patch.object(build_index, "CATS", [("ia", "IA", "IA", ["ejemplo"])]),
                patch.object(build_index, "check_complete", return_value=[]),
                patch.object(build_index, "load_spec", return_value=valid_spec("Ejemplo")),
            ):
                build_index.main()
                first = index.read_text(encoding="utf-8")
                build_index.main()
                second = index.read_text(encoding="utf-8")
            self.assertIn("A &amp; B", first)
            self.assertNotIn("&amp;amp;", first)
            self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
