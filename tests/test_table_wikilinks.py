import unittest

from ayra_package_viewer.builder import split_table_row


class TableWikilinkTests(unittest.TestCase):
    def test_pipe_inside_wikilink_does_not_split_cell(self):
        self.assertEqual(split_table_row("| 9 | [[budget|The budget]] | Decide |"), ["9", "[[budget|The budget]]", "Decide"])

    def test_plain_row_still_splits(self):
        self.assertEqual(split_table_row("| a | b | c |"), ["a", "b", "c"])


if __name__ == "__main__":
    unittest.main()
