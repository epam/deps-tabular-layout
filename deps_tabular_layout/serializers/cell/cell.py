from typing import Optional

from pydantic import Field

from deps_tabular_layout.models import Cell, DataType, EntityId, Point

from ..base_serializer import ConfiguredBaseSerializer
from .alignment import SerializedAlignment
from .borders import SerializedBorders
from .comment import SerializedComment
from .merge_info import SerializedMergeInfo
from .style import SerializedStyle

__all__ = ["SerializedCell"]


class SerializedCell(ConfiguredBaseSerializer):
    id: str
    table_id: str = Field(..., alias="tableId")
    content: str
    data_type: str = Field(None, alias="dataType")
    relative_position: tuple[int, int] = Field(..., alias="relativePosition")
    absolute_position: tuple[int, int] = Field(..., alias="absolutePosition")
    merge: Optional[SerializedMergeInfo] = None
    style: Optional[SerializedStyle] = None
    comment: Optional[SerializedComment] = None
    alignment: Optional[SerializedAlignment] = None
    borders: Optional[SerializedBorders] = None

    @classmethod
    def from_model(cls, cell: Cell) -> "SerializedCell":
        return cls(
            id=cell.id(),
            table_id=cell.table_id(),
            content=cell.content,
            data_type=cell.data_type.value,
            relative_position=(cell.relative_position.x, cell.relative_position.y),
            absolute_position=(cell.absolute_position.x, cell.absolute_position.y),
            merge=SerializedMergeInfo.from_model(cell.merge) if cell.merge else None,
            style=SerializedStyle.from_model(cell.style) if cell.style else None,
            comment=SerializedComment.from_model(cell.comment) if cell.comment else None,
            alignment=SerializedAlignment.from_model(cell.alignment) if cell.alignment else None,
            borders=SerializedBorders.from_model(cell.borders) if cell.borders else None,
        )

    def to_model(self) -> Cell:
        return Cell(
            id_=EntityId(self.id),
            table_id=EntityId(self.table_id),
            content=self.content,
            data_type=DataType(self.data_type) if self.data_type else DataType.STRING,
            relative_position=Point(self.relative_position[0], self.relative_position[1]),
            absolute_position=Point(self.absolute_position[0], self.absolute_position[1]),
            merge=SerializedMergeInfo.to_model(self.merge) if self.merge else None,
            style=SerializedStyle.to_model(self.style) if self.style else None,
            comment=SerializedComment.to_model(self.comment) if self.comment else None,
            alignment=SerializedAlignment.to_model(self.alignment) if self.alignment else None,
            borders=SerializedBorders.to_model(self.borders) if self.borders else None,
        )
