from typing import List
import re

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


def extract_markdown_images(text: str) -> List[tuple[str, str]]:
    res: List[tuple[str, str]] = []

    # suggested images regex:
    # r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(r"\!\[(.*?)\]\((.*?)\)", text)
    for match in matches:
        if len(match) != 2:
            raise Exception("Bad image md match")
        alt = match[0] if isinstance(match[0], str) else ""
        href = match[1] if isinstance(match[1], str) else ""
        res.append((alt, href))

    return res


def extract_markdown_links(text: str) -> List[tuple[str, str]]:
    res: List[tuple[str, str]] = []

    # suggested links regex:
    # r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(r"(?<!\!)\[(.*?)\]\((.*?)\)", text)
    for match in matches:
        if len(match) != 2:
            raise Exception("Bad link md match")
        label = match[0] if isinstance(match[0], str) else ""
        href = match[1] if isinstance(match[1], str) else ""
        res.append((label, href))

    return res
