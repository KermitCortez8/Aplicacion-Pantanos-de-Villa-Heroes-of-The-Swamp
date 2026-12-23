import os
import unittest
from unittest.mock import Mock

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg

from pantano.desktop.music import Music


class MusicTests(unittest.TestCase):
    def test_start_pause_resume_and_retry(self):
        mixer = Mock()
        music = Music(mixer)
        music.start()
        music.pause()
        music.resume()
        mixer.play.assert_called_once_with(-1)
        mixer.pause.assert_called_once()
        mixer.unpause.assert_called_once()
        music.stop()
        mixer.stop.assert_called_once()
        music.start()
        self.assertEqual(mixer.play.call_count, 2)

    def test_muted_retry_and_missing_device(self):
        mixer = Mock()
        music = Music(mixer)
        music.start()
        music.toggle()
        music.stop()
        music.start()
        mixer.play.assert_called_once_with(-1)
        music.toggle()
        self.assertEqual(mixer.play.call_count, 2)
        Music(None).start()
        mixer.play.side_effect = pg.error("audio")
        music.start()
        self.assertFalse(music.available)
