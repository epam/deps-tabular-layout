from typing import Optional

from pydantic import Field

from deps_tabular_layout.models import EntityId, Image, ImageType, Point

from .base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedImage"]


class SerializedImage(ConfiguredBaseSerializer):
    id: str
    file_path: str = Field(..., alias="filePath")
    type: str
    position: Optional[tuple[int, int]] = None
    title: Optional[str] = None
    description: Optional[str] = None

    @classmethod
    def from_model(cls, image: Image) -> "SerializedImage":
        return cls(
            id=image.id(),
            file_path=image.file_path,
            type=image.type,
            position=(image.position.x, image.position.y) if image.position else None,
            title=image.title,
            description=image.description,
        )

    def to_model(self) -> Image:
        return Image(
            id_=EntityId(self.id),
            file_path=self.file_path,
            type_=ImageType(self.type),
            position=Point(*self.position) if self.position else None,
            title=self.title,
            description=self.description,
        )
