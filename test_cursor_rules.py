import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cursor_rules as m
class T(unittest.TestCase):
    def test_python(self):
        self.assertIn("standard library", m.Rules().pick("pkg/app.py"))
    def test_test_wins(self):
        self.assertIn("failing test", m.Rules().pick("test_app.py"))
    def test_unknown(self):
        with self.assertRaises(LookupError):
            m.Rules().pick("image.png")
