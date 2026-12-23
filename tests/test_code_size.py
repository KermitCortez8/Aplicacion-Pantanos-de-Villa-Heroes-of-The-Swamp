"""Límite de líneas físicas para el código propio, incluidas las pruebas."""

import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_LINES = 100
SOURCE_TYPES = {".py", ".js", ".mjs", ".cjs", ".css", ".html", ".jinja", ".jinja2"}
SKIP_DIRS = {".git", ".venv", "__pycache__", "node_modules", ".pytest_cache"}
EXTERNAL = {"archivo", "specify/.specify", "specify/.agents"}
GENERATED = {"dist/Inicio.html", "dist/Jugar.html"}


def source_sizes(root):
    """Descubre también código nuevo fuera de las carpetas actuales."""
    for folder, directories, files in os.walk(root):
        relative = Path(folder).relative_to(root)
        directories[:] = [
            name for name in directories
            if name not in SKIP_DIRS and (relative / name).as_posix() not in EXTERNAL
        ]
        for name in files:
            path = relative / name
            if path.suffix.lower() not in SOURCE_TYPES or path.as_posix() in GENERATED:
                continue
            with (root / path).open(encoding="utf-8") as source:
                yield path.as_posix(), sum(1 for _ in source)


def violations(root):
    return sorted(
        f"{path} ({count} líneas)"
        for path, count in source_sizes(root)
        if count > MAX_LINES
    )


class CodeSizeTests(unittest.TestCase):
    def test_project_limits(self):
        errors = violations(ROOT)
        if errors:
            self.fail(f"Máximo de {MAX_LINES} líneas por archivo. Repartir por responsabilidad.\n"
                      + "\n".join(errors))

    def test_boundary_counts_comments_and_blank_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / "example.py"
            path.write_text("# comentario\n" * 99 + "\n", encoding="utf-8")
            self.assertEqual(violations(root), [])
            with path.open("a", encoding="utf-8") as source:
                source.write("x = 1")
            self.assertEqual(violations(root), ["example.py (101 líneas)"])

    def test_exclusions_do_not_hide_real_templates(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in (
                "dist/Inicio.html", "dist/Jugar.html", "archivo/original.py", "specify/.specify/tool.py",
                "Inicio.html", "Jugar.html", "dist/otro.html",
                ".venv/lib/example.py", "templates/Inicio.html", "new/module.js",
            ):
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("\n" * 101, encoding="utf-8")
            self.assertEqual(violations(root), [
                "Inicio.html (101 líneas)", "Jugar.html (101 líneas)", "dist/otro.html (101 líneas)",
                "new/module.js (101 líneas)", "templates/Inicio.html (101 líneas)",
            ])
