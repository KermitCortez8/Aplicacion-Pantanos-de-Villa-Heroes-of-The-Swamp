import tempfile
import unittest
from pathlib import Path

from pantano.desktop.records import load_record, save_record


class RecordTests(unittest.TestCase):
    def test_fresh_install_and_existing_score(self):
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / "data" / "record.txt"
            self.assertEqual(load_record(record), 0)
            self.assertTrue(save_record(record, 12))
            self.assertEqual(load_record(record), 12)
