import unittest

from ayra_package_viewer.builder import render_markdown


class HardLineBreakTests(unittest.TestCase):
    def test_two_trailing_spaces_keep_signature_lines_separate(self):
        html = render_markdown("Darrell O'Donnell  \nExecutive Director  \nAyra Association")
        self.assertEqual(html, "<p>Darrell O'Donnell<br>Executive Director<br>Ayra Association</p>")

    def test_plain_wrapped_lines_still_join(self):
        self.assertEqual(render_markdown("one line\nwrapped line"), "<p>one line wrapped line</p>")

    def test_hard_breaks_inside_blockquote(self):
        html = render_markdown("> Darrell  \n> Executive Director")
        self.assertIn("Darrell<br>Executive Director", html)

    def test_backslash_hard_break(self):
        self.assertEqual(render_markdown("first\\\nsecond"), "<p>first<br>second</p>")


if __name__ == "__main__":
    unittest.main()
