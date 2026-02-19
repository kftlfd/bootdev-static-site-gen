from typing import List


def markdown_to_blocks(markdown: str) -> List[str]:
    blocks = map(lambda x: x.strip(), markdown.split("\n\n"))
    return list(filter(lambda x: len(x) > 0, blocks))
