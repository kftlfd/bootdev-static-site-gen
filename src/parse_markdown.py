import re
from typing import List

from htmlnode import HTMLNode, ParentNode
from parse_block import block_to_htmlnode, markdown_to_blocks


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)

    nodes: List[HTMLNode] = []

    for block in blocks:
        result = block_to_htmlnode(block)
        nodes.append(result.node)

    return ParentNode("div", nodes)


def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    lines = [line.strip() for line in lines]

    for line in lines:
        match = re.match(r"^#\s+(.*)$", line)
        if match:
            return match.groups()[0]

    raise Exception("markdown title not found")
