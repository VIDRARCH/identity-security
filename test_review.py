import unittest
import json
from pathlib import Path
from review import review, report


class Tests(unittest.TestCase):
    def test_sample(self):
        rows = json.loads(Path("sample.json").read_text())
        self.assertEqual([item[1] for item in review(rows)], ['Review', 'Clear', 'Unknown'])

    def test_invalid(self):
        for value in ([], {}, [None], [{}]):
            with self.assertRaises((ValueError, KeyError)):
                review(value)

    def test_escaping(self):
        self.assertIn("&lt;img", report([("<img>", "Unknown", "A&B")]))

    def test_boundary(self):
        r = dict(account="a",enabled=True,privileged=False,mfa=True,idle_days=90)
        self.assertEqual(review([r])[0][1],"Review")
        self.assertEqual(review([dict(r,idle_days=89)])[0][1],"Clear")
