import unittest

from block import block_to_block_type, BlockType


class TestBlockToBlockType(unittest.TestCase):
    def test_parse_heading(self):
        text = "# heading 1"
        self.assertEqual(block_to_block_type(text), BlockType.HEADING)
        text = "## heading 2"
        self.assertEqual(block_to_block_type(text), BlockType.HEADING)
        text = "###### heading 6"
        self.assertEqual(block_to_block_type(text), BlockType.HEADING)

    def test_parse_code(self):
        text = """```
        ```"""
        self.assertEqual(block_to_block_type(text), BlockType.CODE)
        text = """```
        this is code block
        multi-line
        ```"""
        self.assertEqual(block_to_block_type(text), BlockType.CODE)

    def test_parse_quote(self):
        text = "> quote"
        self.assertEqual(block_to_block_type(text), BlockType.QUOTE)
        text = """> quote
        >more quote
        > end quote"""
        self.assertEqual(block_to_block_type(text), BlockType.QUOTE)

    def test_parse_unordered_list(self):
        text = "- list"
        self.assertEqual(block_to_block_type(text), BlockType.U_LIST)
        text = """- list
        - list 2
        - list 3"""
        self.assertEqual(block_to_block_type(text), BlockType.U_LIST)

    def test_parse_ordered_list(self):
        text = "1. list"
        self.assertEqual(block_to_block_type(text), BlockType.O_LIST)
        text = """1. list
        2. list
        3. list"""
        self.assertEqual(block_to_block_type(text), BlockType.O_LIST)

    def test_parse_paragraph(self):
        text = "paragr"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
        text = "!# paragr"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
        text = "##paragr"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
        text = "-- paragr"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
        text = "1.. paragr"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
        text = "|> paragr"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
        text = "```paragr```"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
