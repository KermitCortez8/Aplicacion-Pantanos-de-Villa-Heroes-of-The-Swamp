"""Atajos de escritorio en estados con teclas compartidas."""

import os
import unittest

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg

from pantano.desktop.controls import key_action


class ShortcutTests(unittest.TestCase):
    def test_escape_depends_on_state(self):
        expected = {
            "menu": None, "help": "menu", "ready": "paused",
            "playing": "paused", "paused": "resume", "over": "menu",
        }
        for state, action in expected.items():
            with self.subTest(state=state):
                self.assertEqual(key_action(pg.K_ESCAPE, state, 0, True), action)

    def test_selection_is_limited_to_menu(self):
        self.assertEqual(key_action(pg.K_LEFT, "menu", 1, True), 0)
        self.assertIsNone(key_action(pg.K_LEFT, "playing", 1, True))

    def test_audio_and_quit(self):
        self.assertEqual(key_action(pg.K_v, "paused", 0, True), "sound")
        self.assertIsNone(key_action(pg.K_v, "paused", 0, False))
        self.assertEqual(key_action(pg.K_q, "paused", 0, False), "quit")
