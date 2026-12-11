import unittest

from ayra_package_viewer.builder import render_markdown


class OrderedListStartTests(unittest.TestCase):
    def test_list_split_by_blank_lines_keeps_numbers(self):
        html = render_markdown("1. One\n\n2. Two\n\n3. Three")
        self.assertIn("<ol><li>One", html)
        self.assertIn('<ol start="2"><li>Two', html)
        self.assertIn('<ol start="3"><li>Three', html)

    def test_list_starting_at_one_has_no_start_attribute(self):
        self.assertEqual(render_markdown("1. One\n2. Two"), "<ol><li>One</li><li>Two</li></ol>")



class SubNumberedItemTests(unittest.TestCase):
    def test_sub_numbered_item_is_a_list_item_with_its_label(self):
        html = render_markdown("3. Three\n\n3A. Three A\n\n4. Four")
        self.assertIn(">3A.</span>Three A", html)
        self.assertIn('<li style="list-style:none">', html)
        self.assertIn('<ol start="4"><li>Four', html)


if __name__ == "__main__":
    unittest.main()
