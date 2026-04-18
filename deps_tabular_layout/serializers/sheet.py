from pydantic import Field

from deps_tabular_layout.models import EntityId, Sheet

from .base_serializer import ConfiguredBaseSerializer
from .image import SerializedImage
from .table import SerializedTable

__all__ = ["SerializedSheet"]


class SerializedSheet(ConfiguredBaseSerializer):
    id: str
    title: str
    is_hidden: bool = Field(..., alias="isHidden")
    tables: list[SerializedTable]
    images: list[SerializedImage]

    @classmethod
    def from_model(cls, sheet: Sheet) -> "SerializedSheet":
        return cls(
            id=sheet.id(),
            title=sheet.title,
            is_hidden=sheet.is_hidden,
            tables=[SerializedTable.from_model(table) for table in sheet.tables],
            images=[SerializedImage.from_model(image) for image in sheet.images],
        )

    def to_model(self) -> Sheet:
        return Sheet(
            id_=EntityId(self.id),
            title=self.title,
            is_hidden=self.is_hidden,
            tables=[table.to_model() for table in self.tables],
            images=[image.to_model() for image in self.images],
        )
