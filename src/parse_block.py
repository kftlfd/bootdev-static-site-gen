from typing import List, Optional
from enum import Enum
import re

from htmlnode import HTMLNode, LeafNode, ParentNode
from parse_inline import text_to_textnodes
from textnode import text_node_to_html_node


def markdown_to_blocks(markdown: str) -> List[str]:
    blocks = map(lambda x: x.strip(), markdown.split("\n\n"))
    return list(filter(lambda x: len(x) > 0, blocks))


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    U_LIST = "unordered_list"
    O_LIST = "ordered_list"


class ParseBlockResult:
    def __init__(self, block_type: BlockType, node: HTMLNode) -> None:
        self.block_type = block_type
        self.node = node


def text_to_children_nodes(text: str) -> List[HTMLNode]:
    text = " ".join(text.split("\n"))
    text = " ".join(text.split())
    children = text_to_textnodes(text)
    return [text_node_to_html_node(n) for n in children]


def block_to_paragraph_node(block: str) -> ParseBlockResult:
    children_nodes = text_to_children_nodes(block)
    node = ParentNode("p", children_nodes)
    return ParseBlockResult(BlockType.PARAGRAPH, node)


def parse_heading_node(block: str) -> Optional[ParseBlockResult]:
    match = re.match(r"^(#{1,6})\s+(.*)?", block)
    groups = match.groups() if match else []
    if len(groups) < 2:
        return None
    node = LeafNode(tag=f"h{len(groups[0])}", value=groups[1])
    return ParseBlockResult(BlockType.HEADING, node)


def split_block_lines(block: str) -> List[str]:
    lines = list(map(lambda x: x.strip(), block.split("\n")))
    while lines and not lines[-1]:
        lines.pop()
    return lines


def lines_to_leaf_nodes(
    lines: List[str], leaf_tag: str | None = None
) -> List[HTMLNode]:
    return [LeafNode(leaf_tag, line) for line in lines]


def lines_to_parent_nodes(lines: List[str], parent_tag: str) -> List[HTMLNode]:
    nodes = []
    for line in lines:
        text_nodes = text_to_textnodes(line)
        html_nodes: List[HTMLNode] = [
            text_node_to_html_node(node) for node in text_nodes
        ]
        node = ParentNode(parent_tag, html_nodes)
        nodes.append(node)
    return nodes


def parse_code_node(block: str) -> Optional[ParseBlockResult]:
    match = re.match(r"^```\n((?:.|\n)*)```$", block)
    groups = match.groups() if match else []
    if len(groups) < 1:
        return None
    lines = split_block_lines(groups[0])
    lines = [line + "\n" for line in lines]
    children = lines_to_leaf_nodes(lines)
    node = ParentNode("code", children)
    node = ParentNode("pre", [node])
    return ParseBlockResult(BlockType.CODE, node)


def clean_quote_line(line: str) -> str:
    match = re.match(r">\s*(.*)", line)
    return match.groups()[0] if match else ""


def parse_quote_block(block: str) -> Optional[ParseBlockResult]:
    lines = split_block_lines(block)
    if not all(line.startswith(">") for line in lines):
        return None

    lines = list(map(clean_quote_line, lines))
    children = lines_to_leaf_nodes(lines)
    node = ParentNode("blockquote", children)
    return ParseBlockResult(BlockType.QUOTE, node)


def clean_u_list_line(line: str) -> str:
    match = re.match(r"-\s+(.*)", line)
    return match.groups()[0] if match else ""


def parse_u_list_block(block: str) -> Optional[ParseBlockResult]:
    lines = split_block_lines(block)
    if not all(line.startswith("- ") for line in lines):
        return None
    lines = list(map(clean_u_list_line, lines))
    children = lines_to_parent_nodes(lines, "li")
    node = ParentNode("ul", children)
    return ParseBlockResult(BlockType.U_LIST, node)


def clean_o_list_line(line: str) -> str:
    match = re.match(r"\d+\.\s+(.*)", line)
    return match.groups()[0] if match else ""


def parse_o_list_block(block: str) -> Optional[ParseBlockResult]:
    lines = split_block_lines(block)
    if not all(re.match(r"^\d\.\s", line) for line in lines):
        return None
    lines = list(map(clean_o_list_line, lines))
    children = lines_to_parent_nodes(lines, "li")
    node = ParentNode("ol", children)
    return ParseBlockResult(BlockType.O_LIST, node)


def block_to_htmlnode(block: str) -> ParseBlockResult:
    for parser in [
        parse_heading_node,
        parse_code_node,
        parse_quote_block,
        parse_u_list_block,
        parse_o_list_block,
    ]:
        result = parser(block)
        if result:
            return result

    return block_to_paragraph_node(block)
