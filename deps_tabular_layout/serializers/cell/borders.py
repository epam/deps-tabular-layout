from typing import Optional

from deps_tabular_layout.models import Borders

from ..base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedBorders"]


class SerializedBorders(ConfiguredBaseSerializer):
    top: Optional[str] = None
    bottom: Optional[str] = None
    left: Optional[str] = None
    right: Optional[str] = None

    @classmethod
    def from_model(cls, borders: Borders) -> "SerializedBorders":
        return cls(
            top=borders.top,
            bottom=borders.bottom,
            left=borders.left,
            right=borders.right,
        )

    def to_model(self) -> Borders:
        return Borders(
            top=self.top,
            bottom=self.bottom,
            left=self.left,
            right=self.right,
        )
