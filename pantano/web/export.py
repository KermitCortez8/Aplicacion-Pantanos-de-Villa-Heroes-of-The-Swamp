"""Generación de las páginas autocontenidas a partir de las vistas del servidor."""

import base64

from pantano.resources import ASSETS, ROOT
from . import create_app
from .pages import asset_directory, render_game, render_landing

DIST = ROOT / "dist"

# Los tipos deben ser idénticos incluso si cambia el registro MIME del sistema.
MIME_TYPES = {
    ".js": "text/javascript",
    ".css": "text/css",
    ".ttf": "font/ttf",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".wav": "audio/wav",
    ".mp3": "audio/mpeg",
}


def data_url(filename):
    directory = asset_directory(filename)
    path = (directory / filename).resolve()
    if not path.is_relative_to(directory):
        raise ValueError(f"Recurso fuera del directorio público: {filename}")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{MIME_TYPES[path.suffix]};base64,{encoded}"


def export_site(destination=DIST):
    """Genera el par completo antes de reemplazar los archivos del jugador."""
    with create_app().app_context():
        landing = render_landing(
            asset=data_url, game_url="Jugar.html", guide_url="Jugar.html#guia"
        )
        game = render_game(asset=data_url, landing_url="Inicio.html")

    license_text = (ASSETS / "fonts/OFL.txt").read_text(encoding="utf-8")
    notice = f"\n<!-- Jersey 10\n{license_text}\n-->\n"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "Inicio.html").write_text(landing + notice, encoding="utf-8")
    (destination / "Jugar.html").write_text(game + notice, encoding="utf-8")
