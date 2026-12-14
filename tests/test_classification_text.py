import unittest

from ayra_package_viewer.builder import CLASSIFICATION_LEVELS, classification_strip


class ReaderTextTests(unittest.TestCase):
    def test_every_level_has_reader_text_without_author_guidance(self):
        for label, level in CLASSIFICATION_LEVELS.items():
            self.assertTrue(level["reader_text"], label)
            self.assertNotIn("Use for", level["reader_text"], label)

    def test_strip_shows_reader_text(self):
        html = classification_strip(["CONFIDENTIAL:BOARD"])
        self.assertIn("For Directors and the Secretary only", html)
        self.assertNotIn("Use for material", html)


if __name__ == "__main__":
    unittest.main()
