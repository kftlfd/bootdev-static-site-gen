import unittest

from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            None, None, None, {"href": "http://localhost", "target": "_blank"}
        )
        attrs = node.props_to_html()
        self.assertEqual(attrs, ' href="http://localhost" target="_blank"')

    def test_props_to_html_none(self):
        node = HTMLNode(None, None, None, None)
        attrs = node.props_to_html()
        self.assertEqual(attrs, "")

    def test_props_to_html_empty(self):
        node = HTMLNode(None, None, None, {})
        attrs = node.props_to_html()
        self.assertEqual(attrs, "")


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_with_props_to_html(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(), '<a href="https://www.google.com">Click me!</a>'
        )


if __name__ == "__main__":
    unittest.main()
