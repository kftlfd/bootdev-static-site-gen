from typing import List


class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: List["HTMLNode"] | None = None,
        props: dict | None = None,
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        raise NotImplementedError("")

    def props_to_html(self) -> str:
        if self.props is None:
            return ""

        attrs = ""
        for key, val in self.props.items():
            attrs += f' {str(key)}="{str(val)}"'
        return attrs

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(
        self,
        tag: str | None,
        value: str | None,
        props: dict | None = None,
    ) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("LeadNode must have a value")

        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        tag = f'"{self.tag}"' if self.tag is not None else None
        return f'LeafNode({tag}, "{self.value}", {self.props})'


class ParentNode(HTMLNode):
    def __init__(
        self,
        tag: str,
        children: List["HTMLNode"],
        props: dict | None = None,
    ) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if not self.tag:
            raise ValueError("ParentNode must have a tag")

        if not self.children:
            raise ValueError("ParentNode must have children")

        html = f"<{self.tag}{self.props_to_html()}>"
        for node in self.children:
            html += node.to_html()
        html += f"</{self.tag}>"

        return html

    def __repr__(self) -> str:
        return f'ParentNode("{self.tag}", "{self.children}")'
