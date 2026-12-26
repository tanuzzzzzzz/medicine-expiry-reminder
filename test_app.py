"""Exercise the actual Streamlit forms against a disposable SQLite database."""
import os
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().with_name("app.py")


class InventoryTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(work.name)
        self.ui = AppTest.from_file(str(APP)).run()

    def add(self, name, days):
        self.ui.text_input[0].set_value(name)
        self.ui.date_input[0].set_value(date.today() + timedelta(days=days))
        self.ui.button[0].click().run()
        self.assertFalse(self.ui.exception)

    def counts(self):
        return [int(metric.value) for metric in self.ui.metric]

    def test_expiry_boundaries(self):
        for days in (-1, 0, 7, 8):
            self.add(f"Sample {days}", days)
        self.assertEqual(self.counts(), [4, 1, 2, 1])

    def test_blank_name(self):
        self.add("   ", 8)
        self.assertTrue(self.ui.error)
        self.assertEqual(self.counts(), [0, 0, 0, 0])

    def test_search_edit_delete(self):
        self.add("Sample A", 3)
        self.add("Sample B", 10)
        self.ui.text_input[1].set_value("pLe a").run()
        self.assertEqual(len(self.ui.subheader), 1)
        self.assertIn("Sample A", self.ui.subheader[0].value)
        self.assertEqual(self.counts(), [2, 0, 1, 1])
        self.ui.date_input[1].set_value(date.today() - timedelta(days=1))
        self.ui.button[1].click().run()
        self.assertEqual(self.counts(), [2, 1, 0, 1])
        self.ui.button[2].click().run()
        self.assertEqual(self.counts(), [1, 0, 0, 1])


if __name__ == "__main__":
    unittest.main()
