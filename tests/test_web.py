"""Contratos públicos del servidor, la exportación y las reglas compartidas."""

import json
import tempfile
import unittest
from pathlib import Path

from pantano.desktop.flight import RULES
from pantano.web import create_app
from pantano.web.export import data_url, export_site
from pantano.web.pages import WEB_STATIC


class WebTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_independent_apps_use_desktop_rules(self):
        self.assertEqual(self.app.config["GAME_RULES"], RULES)
        self.app.config["GAME_RULES"]["birds"].clear()
        self.assertEqual(len(RULES["birds"]), 3)
        self.assertEqual(create_app().config["GAME_RULES"], RULES)

    def test_old_links_and_assets(self):
        for route in (
            "/", "/game", "/home", "/static/art/aves.png", "/static/js/main.js",
            "/static/css/landing.css", "/static/fonts/OFL.txt", "/static/audio/humedal.mp3",
        ):
            with self.subTest(route=route), self.client.get(route) as response:
                self.assertEqual(response.status_code, 200)
        self.assertIn(b'data-about="yes"', self.client.get("/home").data)
        self.assertIn(b'href="/"', self.client.get("/game").data)
        with self.client.get("/static/juego.json") as response:
            self.assertEqual(response.get_json(), RULES)

    def test_private_files_are_not_served(self):
        for route in (
            "/archivo/original-2024/app.py", "/data/record.txt", "/static/data/record.txt",
            "/specify/README.md", "/static/../resources.py", "/static/js/../../pages.py",
            "/static/%2E%2E/%2E%2E/data/record.txt",
        ):
            with self.subTest(route=route), self.client.get(route) as response:
                self.assertEqual(response.status_code, 404)

    def test_landing(self):
        landing = self.client.get("/").get_data(as_text=True)
        self.assertIn('href="/game"', landing)
        self.assertIn('id="refugio"', landing)
        self.assertNotIn("<audio", landing)
        self.assertIn("sernanp", landing)
        self.assertIn("rsis.ramsar.org", landing)
        photos = json.loads((WEB_STATIC / "photos/creditos.json").read_text(encoding="utf-8"))
        self.assertEqual(len(photos), 3)
        for photo in photos:
            self.assertIn(photo["author"], landing)
            self.assertIn(photo["source"], landing)
            self.assertIn(photo["alt"], landing)
            with self.client.get("/static/photos/" + photo["file"]) as response:
                self.assertEqual(response.mimetype, "image/jpeg")


class ExportTests(unittest.TestCase):
    def test_standalone_pair(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "portable"
            export_site(target)
            landing = (target / "Inicio.html").read_text(encoding="utf-8")
            game = (target / "Jugar.html").read_text(encoding="utf-8")
        for page in (landing, game):
            self.assertNotIn('"/static/', page)
            self.assertIn("SIL OPEN FONT LICENSE", page)
        self.assertIn('href="Jugar.html"', landing)
        self.assertIn('href="Jugar.html#guia"', landing)
        self.assertEqual(landing.count("data:image/jpeg;base64,"), 3)
        self.assertIn('href="Inicio.html"', game)
        for mime in (
            "image/png", "image/svg+xml", "audio/mpeg", "text/javascript", "text/css", "font/ttf",
        ):
            self.assertIn(f"data:{mime};base64,", game)

    def test_export_refuses_outside_resources(self):
        with self.assertRaises(ValueError):
            data_url("photos/../../pages.py")
