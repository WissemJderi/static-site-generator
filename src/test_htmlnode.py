import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):

    def test_props_to_html_with_multiple_props(self):
        node = HTMLNode(
            tag="a",
            value="Google",
            props={"href": "https://www.google.com", "target": "_blank"},
        )
        expected = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_props_to_html_with_no_props(self):
        node = HTMLNode(tag="p", value="Hello World")
        self.assertEqual(node.props_to_html(), "")

    def test_repr_displays_fields(self):
        node = HTMLNode(tag="p", value="Hi", children=[], props={"class": "text"})
        repr_str = repr(node)
        self.assertIn("tag='p'", repr_str)
        self.assertIn("value='Hi'", repr_str)
        self.assertIn("{'class': 'text'}", repr_str)


if __name__ == "__main__":
    unittest.main()
