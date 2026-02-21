from enum import Enum

import re


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    U_LIST = "unordered_list"
    O_LIST = "ordered_list"


def block_to_block_type(text: str) -> BlockType:
    if re.match(r"^[#]{1,6}\s\w", text):
        return BlockType.HEADING

    if re.match(r"^```\n(.|\n)*?```$", text):
        return BlockType.CODE

    lines = list(map(lambda x: x.strip(), text.split("\n")))

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.U_LIST

    if all(re.match(r"^\d\.\s", line) for line in lines):
        return BlockType.O_LIST

    return BlockType.PARAGRAPH
