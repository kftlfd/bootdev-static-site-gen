from typing import List

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: List[TextNode], delimiter: str, text_type: TextType
) -> List[TextNode]:
    res: List[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT or delimiter not in node.text:
            res.append(node)
            continue

        segments = node.text.split(delimiter)

        if len(segments) < 3:
            raise Exception(
                f"Invalid markdown: missing closing delimeter for '{delimiter}'"
            )

        center_text = "".join(segments[1:-1])

        res.append(TextNode(segments[0], node.text_type))
        res.append(TextNode(center_text, text_type))
        res.append(TextNode(segments[-1], node.text_type))

    return res
