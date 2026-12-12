import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from counter_strike_2_external.presets import PRESETS, names


class PresetTests(unittest.TestCase):
    def test_names(self):
        self.assertEqual(names(), ['ESP', 'Triggerbot', 'Aimbot'])

    def test_notes_are_text(self):
        for note in PRESETS.values():
            self.assertIsInstance(note, str)
            self.assertTrue(note.strip())


if __name__ == "__main__":
    unittest.main()
# rfuz-7706
