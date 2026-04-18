from dataclasses import asdict
from typing import Any, Optional

from .....cell import Alignment, Borders, Cell, Comment, DataType, MergeInfo, Style
from .....shared import EntityId, Point
from ...abstract_builder import AbstractSheetBuilder
from ..table import Table
from .cell_factory_inputs import CommentInput, FormatInput, PositionInput

__all__ = ["TableBuilder"]

RAW_TABLE_PLACEMENT = tuple[tuple[int, int], tuple[int, int]]


class TableBuilder(AbstractSheetBuilder):
    def __init__(
        self,
        *,
        left_top_corner: tuple[int, int],
        right_bottom_corner: tuple[int, int],
        parent: Any = None,
    ) -> None:
        super().__init__(parent=parent)

        self._id: Optional[EntityId] = None
        self._sheet_id: Optional[EntityId] = None

        self._create_placement_from(left_top_corner, right_bottom_corner)

        self._processed_rows: set[int] = set()
        self._processed_columns: set[int] = set()

    @property
    def min_column(self) -> int:
        return self._placement[0].x

    @property
    def max_column(self) -> int:
        return self._placement[1].x

    @property
    def min_row(self) -> int:
        return self._placement[0].y

    @property
    def max_row(self) -> int:
        return self._placement[1].y

    def record_cell(
        self,
        content: str,
        position: PositionInput,
        data_type: DataType = DataType.STRING,
        comment: Optional[CommentInput] = None,
        format_: Optional[FormatInput] = None,
    ) -> Cell:
        absolute_position = Point(*position.absolute_position)

        self._validate_cell_position(absolute_position)
        self._update_processed_positions(absolute_position)

        return Cell(
            id_=EntityId(),
            table_id=self._id or self._with_id()._id,  # noqa: WPS437
            content=content,
            relative_position=Point(*position.relative_position),
            absolute_position=absolute_position,
            data_type=data_type,
            merge=MergeInfo(*position.merge) if position.merge else None,
            style=Style(**asdict(format_.style)) if format_ and format_.style else None,
            comment=Comment(author=comment.author, content=comment.content) if comment else None,
            alignment=Alignment(**asdict(format_.alignment)) if format_ and format_.alignment else None,
            borders=Borders(**asdict(format_.borders)) if format_ and format_.borders else None,
        )

    def _with_id(self, id_: Optional[str] = None) -> "TableBuilder":
        self._ensure_field_not_set("_id")
        self._id = EntityId(id_)

        return self

    def _create_placement_from(self, left_top_corner: tuple[int, int], right_bottom_corner: tuple[int, int]) -> None:
        if left_top_corner[0] > right_bottom_corner[0] or left_top_corner[1] > right_bottom_corner[1]:
            raise RuntimeError(f"Invalid coordinates for table placement: {left_top_corner} to {right_bottom_corner}")

        self._placement = Point(*left_top_corner), Point(*right_bottom_corner)

    def _update_processed_positions(self, cell_position: Point) -> None:
        self._processed_columns.add(cell_position.x)
        self._processed_rows.add(cell_position.y)

    def _validate_cell_position(self, cell_position: Point) -> None:
        if self.min_column <= cell_position.x <= self.max_column and self.min_row <= cell_position.y <= self.max_row:
            return

        raise RuntimeError(f"Cell position out of table placement. {cell_position} not in {self._placement}")

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Table:
        return Table(
            id_=self._id or self._with_id()._id,  # noqa: WPS437
            sheet_id=(
                self._sheet_id if self._sheet_id else (self._parent._id or self._parent._with_id()._id)  # noqa: WPS437
            ),
            row_count=len(self._processed_rows),
            column_count=len(self._processed_columns),
            placement=self._placement,
        )
