from pydantic import Field

from deps_tabular_layout.models import EntityId, Point, Table

from .base_serializer import ConfiguredBaseSerializer

TablePlacement = tuple[tuple[int, int], tuple[int, int]]

__all__ = ["SerializedTable"]


class SerializedTable(ConfiguredBaseSerializer):
    id: str
    sheet_id: str = Field(..., alias="sheetId")
    column_count: int = Field(..., alias="columnCount")
    row_count: int = Field(..., alias="rowCount")
    placement: TablePlacement

    @classmethod
    def from_model(cls, table: Table) -> "SerializedTable":
        return cls(
            id=table.id(),
            sheet_id=table.sheet_id(),
            column_count=table.column_count,
            row_count=table.row_count,
            placement=((table.placement[0].x, table.placement[0].y), (table.placement[1].x, table.placement[1].y)),
        )

    def to_model(self) -> Table:
        return Table(
            id_=EntityId(self.id),
            sheet_id=EntityId(self.sheet_id),
            column_count=self.column_count,
            row_count=self.row_count,
            placement=(
                Point(self.placement[0][0], self.placement[0][1]),
                Point(self.placement[1][0], self.placement[1][1]),
            ),
        )
