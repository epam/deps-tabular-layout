from typing import Optional

from pydantic import Field

from deps_tabular_layout.models import Style

from ..base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedStyle"]


class SerializedStyle(ConfiguredBaseSerializer):
    background_color: Optional[str] = Field(None, alias="backgroundColor")
    color: Optional[str] = None
    hyperlink: Optional[bool] = None
    bold: Optional[bool] = None
    italic: Optional[bool] = None
    font_name: Optional[str] = Field(None, alias="fontName")
    font_size: Optional[str] = Field(None, alias="fontSize")
    underlined: Optional[bool] = None
    strikethrough: Optional[bool] = None

    @classmethod
    def from_model(cls, style: Style) -> "SerializedStyle":
        return cls(
            background_color=style.background_color,
            color=style.color,
            hyperlink=style.hyperlink,
            bold=style.bold,
            italic=style.italic,
            font_name=style.font_name,
            font_size=style.font_size,
            underlined=style.underlined,
            strikethrough=style.strikethrough,
        )

    def to_model(self) -> Style:
        return Style(
            background_color=self.background_color,
            color=self.color,
            hyperlink=self.hyperlink,
            bold=self.bold,
            italic=self.italic,
            font_name=self.font_name,
            font_size=self.font_size,
            underlined=self.underlined,
            strikethrough=self.strikethrough,
        )
