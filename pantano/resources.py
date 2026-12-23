"""Ubicaciones independientes del directorio de trabajo y reglas de ambas ediciones."""

import json
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parent
ASSETS = PACKAGE / "assets"


def load_rules():
    """Cada edición recibe su propia copia de la configuración de vuelo."""
    return json.loads((ASSETS / "juego.json").read_text(encoding="utf-8"))
