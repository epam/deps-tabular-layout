from dataclasses import dataclass
from typing import Optional

__all__ = ["PositionInput", "StyleInput", "CommentInput", "AlignmentInput", "BordersInput", "FormatInput"]


@dataclass
class StyleInput:
    background_color: Optional[str] = None
    color: Optional[str] = None
    hyperlink: Optional[bool] = None
    bold: Optional[bool] = None
    italic: Optional[bool] = None
    font_name: Optional[str] = None
    font_size: Optional[str] = None
    underlined: Optional[bool] = None
    strikethrough: Optional[bool] = None


@dataclass
class CommentInput:
    author: str
    content: str


@dataclass
class AlignmentInput:
    horizontal: Optional[str] = None
    vertical: Optional[str] = None
    rotation: Optional[int] = None


@dataclass
class BordersInput:
    top: Optional[str] = None
    bottom: Optional[str] = None
    left: Optional[str] = None
    right: Optional[str] = None


@dataclass
class FormatInput:
    style: Optional[StyleInput] = None
    alignment: Optional[AlignmentInput] = None
    borders: Optional[BordersInput] = None


@dataclass
class PositionInput:
    relative_position: tuple[int, int]
    absolute_position: tuple[int, int]
    merge: Optional[tuple[int, int]] = None
