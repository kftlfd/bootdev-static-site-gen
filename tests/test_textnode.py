import sys
import unittest
from pathlib import Path

if (
    src_path := str(Path(__file__).resolve().parent.parent.joinpath("src"))
) not in sys.path:
    sys.path.append(src_path)


from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node1 = TextNode("This is a text node", TextType.TEXT_BOLD)
        node2 = TextNode("This is a text node", TextType.TEXT_BOLD)
        self.assertEqual(node1, node2)

    def test_not_eq_text(self):
        node1 = TextNode("This is a text node", TextType.TEXT_BOLD)
        node2 = TextNode("This is another node", TextType.TEXT_BOLD)
        self.assertNotEqual(node1, node2)

    def test_not_eq_type(self):
        node1 = TextNode("This is a text node", TextType.TEXT_BOLD)
        node2 = TextNode("This is a text node", TextType.TEXT_ITALICS)
        self.assertNotEqual(node1, node2)

    def test_not_eq_url(self):
        node1 = TextNode("This is a text node", TextType.LINK, "url1")
        node2 = TextNode("This is a text node", TextType.LINK)
        self.assertNotEqual(node1, node2)

        node2 = TextNode("This is a text node", TextType.LINK, "url2")
        self.assertNotEqual(node1, node2)

    def test_not_eq_obj(self):
        node = TextNode("This is a text node", TextType.TEXT_BOLD)
        self.assertNotEqual(node, {})

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")


if __name__ == "__main__":
    unittest.main()
