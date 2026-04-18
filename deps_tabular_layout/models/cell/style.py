from typing import Optional

from ..shared import Guard, ImmutableCheck

__all__ = ["Style"]


class Style:  # noqa:WPS230
    background_color = Guard[str](str, ImmutableCheck())
    color = Guard[str](str, ImmutableCheck())
    hyperlink = Guard[bool](bool, ImmutableCheck())
    bold = Guard[bool](bool, ImmutableCheck())
    italic = Guard[bool](bool, ImmutableCheck())
    font_name = Guard[str](str, ImmutableCheck())
    font_size = Guard[str](str, ImmutableCheck())
    underlined = Guard[bool](bool, ImmutableCheck())
    strikethrough = Guard[bool](bool, ImmutableCheck())

    def __init__(
        self,
        background_color: Optional[str] = None,
        color: Optional[str] = None,
        hyperlink: Optional[bool] = None,
        bold: Optional[bool] = None,
        italic: Optional[bool] = None,
        font_name: Optional[str] = None,
        font_size: Optional[str] = None,
        underlined: Optional[bool] = None,
        strikethrough: Optional[bool] = None,
    ) -> None:
        if background_color is not None:
            self.background_color = background_color
        if color is not None:
            self.color = color
        if hyperlink is not None:
            self.hyperlink = hyperlink
        if bold is not None:
            self.bold = bold
        if italic is not None:
            self.italic = italic
        if font_name is not None:
            self.font_name = font_name
        if font_size is not None:
            self.font_size = font_size
        if underlined is not None:
            self.underlined = underlined
        if strikethrough is not None:
            self.strikethrough = strikethrough

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)  # noqa:WPS222
            and other.background_color == self.background_color
            and other.color == self.color
            and other.hyperlink == self.hyperlink
            and other.bold == self.bold
            and other.italic == self.italic
            and other.font_name == self.font_name
            and other.font_size == self.font_size
            and other.underlined == self.underlined
            and other.strikethrough == self.strikethrough
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"background_color={self.background_color!r}, "
            + f"color={self.color!r}, "
            + f"hyperlink={self.hyperlink!r}, "
            + f"bold={self.bold!r}, "
            + f"italic={self.italic!r}, "
            + f"font_name={self.font_name!r}, "
            + f"font_size={self.font_size!r}, "
            + f"underlined={self.underlined!r}, "
            + f"strikethrough={self.strikethrough!r})"
        )

    def __str__(self) -> str:
        styles = []
        if self.bold:
            styles.append("bold")
        if self.italic:
            styles.append("italic")
        if self.underlined:
            styles.append("underlined")
        if self.strikethrough:
            styles.append("strikethrough")
        if self.hyperlink:
            styles.append("hyperlink")
        style_str = ", ".join(styles) if styles else "no special styles"
        return (
            f"Text formatted with {self.font_name} ({self.font_size}pt), "
            + f"colors: background {self.background_color}, text {self.color}; "
            + f"Styles: {style_str}."
        )
