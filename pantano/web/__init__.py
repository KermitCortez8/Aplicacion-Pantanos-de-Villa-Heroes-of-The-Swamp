"""Construcción de la aplicación web y carga de sus datos de presentación."""

import json

from flask import Flask

from pantano.resources import load_rules
from .pages import WEB_STATIC, pages


def create_app():
    app = Flask(__name__, static_folder=None)
    credits = WEB_STATIC / "photos" / "creditos.json"
    app.config.from_mapping(
        GAME_RULES=load_rules(),
        PHOTOS=json.loads(credits.read_text(encoding="utf-8")),
    )
    app.register_blueprint(pages)
    return app
