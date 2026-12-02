import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import quotememory

class QuoteMemoryTests(unittest.TestCase):
    def test_saves_quote_and_offsets(self):
        row = quotememory.save("the port is 443", "notes.md", 10, 24)
        self.assertEqual(row["start"], 10)
        self.assertEqual(row["end"], 24)

    def test_paraphrase_field_rejected(self):
        with self.assertRaises(ValueError):
            quotememory.reject_paraphrase({
                "quote": "the port is 443",
                "paraphrase": "port 443",
                "file": "notes.md",
                "start": 0,
                "end": 4,
            })

    def test_reversed_offsets_rejected(self):
        with self.assertRaises(ValueError):
            quotememory.save("quote", "notes.md", 5, 5)

    def test_blank_quote_rejected(self):
        with self.assertRaises(ValueError):
            quotememory.save("  ", "notes.md", 0, 2)

if __name__ == "__main__":
    unittest.main()
