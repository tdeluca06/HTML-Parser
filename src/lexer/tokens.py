from dataclasses import dataclass
from enum import Enum


class TokenType(Enum):
    TAG_OPEN = "TAG_OPEN"
    TAG_CLOSE = "TAG_CLOSE"
    SELF_CLOSING_TAG = "SELF_CLOSING_TAG"
    IDENTIFIER = "IDENTIFIER"
    ATTR_NAME = "ATTR_NAME"
    ATTR_VALUE = "ATTR_VALUE"
    TEXT = "TEXT"
    COMMENT = "COMMENT"
    EOF = "EOF"


@dataclass
class Token:
    type: TokenType
    value: str | None
