import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import app


class SlugTest(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(app.slugify("A b_c"), "a-b-c")


if __name__ == "__main__":
    unittest.main()
