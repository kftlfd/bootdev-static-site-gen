import unittest

from textnode import TextNode, TextType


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


if __name__ == "__main__":
    unittest.main()
