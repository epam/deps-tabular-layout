from typing import Optional

from deps_tabular_layout.models import Alignment

from ..base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedAlignment"]


class SerializedAlignment(ConfiguredBaseSerializer):
    horizontal: Optional[str] = None
    vertical: Optional[str] = None
    rotation: Optional[int] = None

    @classmethod
    def from_model(cls, alignment: Alignment) -> "SerializedAlignment":
        return cls(
            horizontal=alignment.horizontal,
            vertical=alignment.vertical,
            rotation=alignment.rotation,
        )

    def to_model(self) -> Alignment:
        return Alignment(
            horizontal=self.horizontal,
            vertical=self.vertical,
            rotation=self.rotation,
        )
