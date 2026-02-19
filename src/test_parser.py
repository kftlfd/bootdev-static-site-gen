import unittest

from parser import split_nodes_delimiter
from textnode import TextNode, TextType


class TestSplitNodesDelimeter(unittest.TestCase):
    def test_splits(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.TEXT_CODE)
        exp = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.TEXT_CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertListEqual(new_nodes, exp)
