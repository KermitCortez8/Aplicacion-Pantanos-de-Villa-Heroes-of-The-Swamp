"""Páginas compartidas por el servidor y la exportación portátil."""

from pathlib import Path

from flask import Blueprint, current_app, render_template, send_from_directory, url_for

from pantano.resources import ASSETS

pages = Blueprint("pages", __name__)
WEB_STATIC = Path(__file__).resolve().parent / "static"
GAME_MODULES = (
    "aim", "maneuvers", "trajectory", "collect", "threats", "boss", "threatView", "effects", "particles", "scenery", "sounds",
    "dash", "dashView", "touch", "supports",
    "route", "routeView", "clock", "controls", "flight", "hazards", "menu", "music", "records", "scene",
    "scoreboard", "session", "view", "platforms", "platformScene", "modes", "movement", "platformFx",
)


def asset_directory(filename):
    """Conserva una sola URL pública para los dos directorios de recursos."""
    return WEB_STATIC if filename.partition("/")[0] in {"css", "js", "photos"} else ASSETS


@pages.get("/static/<path:filename>")
def static_file(filename):
    return send_from_directory(asset_directory(filename), filename)


def asset_url(filename):
    return url_for("pages.static_file", filename=filename)


def render_game(*, asset, landing_url, about=False):
    return render_template(
        "index.html",
        asset=asset,
        modules={f"#game/{key}": asset(f"js/{key}.js") for key in GAME_MODULES},
        rules=current_app.config["GAME_RULES"],
        about=about,
        landing_url=landing_url,
    )


def render_landing(*, asset, game_url, guide_url):
    return render_template(
        "landing.html",
        asset=asset,
        photos=current_app.config["PHOTOS"],
        game_url=game_url,
        guide_url=guide_url,
    )


@pages.get("/")
def landing():
    return render_landing(
        asset=asset_url, game_url=url_for("pages.game"), guide_url=url_for("pages.home")
    )


@pages.get("/game")
def game():
    return render_game(asset=asset_url, landing_url=url_for("pages.landing"))


@pages.get("/home")
def home():
    return render_game(asset=asset_url, landing_url=url_for("pages.landing"), about=True)
