"""Comprueba las entregas y sus enlaces locales sin cambiar la selección de Spec Kit."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

KIT = Path(__file__).resolve().parent
SPECIFY = KIT / ".specify"
SPECS = KIT / "specs"
CHECK = SPECIFY / "scripts" / "python" / "check_prerequisites.py"


def check_feature(folder):
    env = dict(
        os.environ,
        SPECIFY_INIT_DIR=str(KIT),
        SPECIFY_FEATURE_DIRECTORY=str(folder.relative_to(KIT)),
        SPECIFY_FEATURE_NO_PERSIST="1",
    )
    result = subprocess.run(
        [sys.executable, str(CHECK), "--json", "--require-spec", "--require-tasks"],
        cwd=KIT,
        env=env,
        check=True,
        stdout=subprocess.PIPE,
    )
    resolved = Path(json.loads(result.stdout)["FEATURE_DIR"])
    if resolved != folder:
        raise SystemExit(f"Se esperaba {folder} y Spec Kit eligió {resolved}")
    print(f"{folder.name} · especificación, plan y tareas disponibles")


def check_links(documents):
    count = 0
    errors = []
    for document in documents:
        content = document.read_text(encoding="utf-8")
        for ref in re.findall(r"\]\(([^)]+)\)", content):
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            count += 1
            target = document.parent / unquote(url.path) if url.path else document
            if not target.exists():
                errors.append(f"{document.relative_to(KIT.parent)} -> {ref}")
            elif url.fragment and target.suffix == ".md":
                anchor = unquote(url.fragment)
                if f'id="{anchor}"' not in target.read_text(encoding="utf-8"):
                    errors.append(f"{document.relative_to(KIT.parent)} -> {ref} (ancla ausente)")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{count} enlaces locales comprobados.")


def main():
    features = sorted(folder for folder in SPECS.glob("[0-9]*-*") if folder.is_dir())
    if not features:
        raise SystemExit("Faltan las especificaciones del proyecto.")
    for folder in features:
        check_feature(folder)
    documents = [
        KIT.parent / "README.md",
        KIT / "README.md",
        SPECIFY / "memory" / "constitution.md",
        *SPECS.rglob("*.md"),
    ]
    check_links(documents)


if __name__ == "__main__":
    main()
