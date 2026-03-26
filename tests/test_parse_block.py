import sys
import unittest
from pathlib import Path

if (
    src_path := str(Path(__file__).resolve().parent.parent.joinpath("src"))
) not in sys.path:
    sys.path.append(src_path)


from parse_block import (
    BlockType,
    block_to_htmlnode,
    markdown_to_blocks,
)


class TestMdToBlocks(unittest.TestCase):
    def test_split_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


class TestBlockToHTMLNode(unittest.TestCase):
    def test_parse_heading(self):
        text = "# heading 1"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.HEADING)
        self.assertEqual(res.node.to_html(), "<h1>heading 1</h1>")

        text = "## heading 2"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.HEADING)
        self.assertEqual(res.node.to_html(), "<h2>heading 2</h2>")

        text = "###### heading 6"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.HEADING)
        self.assertEqual(res.node.to_html(), "<h6>heading 6</h6>")

    def test_parse_code(self):
        text = """```
        ```"""
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.CODE)

        text = """```
this is code block
multi-line
```"""
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.CODE)

    def test_parse_quote(self):
        text = "> quote"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.QUOTE)

        text = """> quote
        >more quote
        > end quote"""
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.QUOTE)

    def test_parse_unordered_list(self):
        text = "- list"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.U_LIST)

        text = """- list
        - list 2
        - list 3"""
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.U_LIST)

    def test_parse_ordered_list(self):
        text = "1. list"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.O_LIST)

        text = """1. list
        2. list
        3. list"""
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.O_LIST)

    def test_parse_paragraph(self):
        text = "paragr"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)

        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)

        text = "##paragr"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)

        text = "-- paragr"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)

        text = "1.. paragr"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)

        text = "|> paragr"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)

        text = "```paragr```"
        res = block_to_htmlnode(text)
        self.assertEqual(res.block_type, BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
