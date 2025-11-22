class Node:
    def __init__(self, parent: "Node | None" = None) -> None:
        self.parent = parent
        self.children: list["Node"] = []

    def append(self, child: "Node") -> None:
        self.children.append(child)
        child.parent = self


class ElementNode(Node):
    def __init__(
        self, tag: str = "", attrs: dict[str, str] = None, parent: Node | None = None
    ) -> None:
        super().__init__(parent)
        self.tag = tag
        self.attrs = attrs or {}


class TextNode(Node):
    def __init__(self, text: str = "", parent: Node | None = None) -> None:
        super().__init__(parent)
        self.text = text


class CommentNode(Node):
    def __init__(self, text: str = "", parent: Node | None = None) -> None:
        super().__init__(parent)
        self.text = text


class DocumentNode(Node):
    def __init__(self, doctype: str | None = None) -> None:
        super().__init__(parent=None)
        self.doctype = doctype
