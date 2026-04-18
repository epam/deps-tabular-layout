from typing import Any, Optional

from ...shared import EntityId, Point
from .abstract_builder import AbstractSheetBuilder
from .image import Image, ImageType
from .sheet import Sheet
from .table import Table, TableBuilder

__all__ = ["SheetBuilder"]


class SheetBuilder(AbstractSheetBuilder):
    def __init__(self, *, parent: Any = None) -> None:
        super().__init__(parent=parent)

        self._id: Optional[EntityId] = None
        self._title: Optional[str] = None
        self._is_hidden: Optional[bool] = None
        self._tables: list[Table] = []
        self._images: list[Image] = []

    def with_title(self, title: str) -> "SheetBuilder":
        self._ensure_field_not_set("_title")
        self._title = title
        return self

    def with_visibility(self, is_hidden: bool) -> "SheetBuilder":
        self._ensure_field_not_set("_is_hidden")
        self._is_hidden = is_hidden
        return self

    def with_table(self, left_top_corner: tuple[int, int], right_bottom_corner: tuple[int, int]) -> "TableBuilder":
        return self._TableBuilder(left_top_corner=left_top_corner, right_bottom_corner=right_bottom_corner, parent=self)

    def with_image(
        self,
        file_path: str,
        type_: ImageType,
        position: Optional[tuple[int, int]] = None,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> "SheetBuilder":
        self._images.append(
            Image(
                id_=EntityId(),
                file_path=file_path,
                type_=type_,
                position=Point(*position) if position else None,
                title=title,
                description=description,
            ),
        )
        return self

    def _with_id(self, id_: Optional[str] = None) -> "SheetBuilder":
        self._ensure_field_not_set("_id")
        self._id = EntityId(id_)

        return self

    def _add_to_parent(self) -> None:
        pass

    def _add_table(self, table: Table) -> None:
        self._tables.append(table)

    def _build(self) -> Sheet:
        return Sheet(
            id_=self._id or EntityId(),
            title=self._title,
            is_hidden=self._is_hidden,
            tables=self._tables,
            images=self._images,
        )

    class _TableBuilder(TableBuilder):
        def _add_to_parent(self) -> None:
            self._parent._add_table(self._build())  # noqa: WPS437
