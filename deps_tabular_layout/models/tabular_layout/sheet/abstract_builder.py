from abc import ABC
from typing import Optional

from ...abstract_builder import AbstractBuilder
from .image import ImageType

__all__ = ["AbstractSheetBuilder"]


class AbstractSheetBuilder(AbstractBuilder, ABC):
    def with_title(self, title: str) -> "AbstractSheetBuilder":
        self._add_element_to_parent()

        return self._parent.with_title(title)

    def with_visibility(self, is_hidden: bool) -> "AbstractSheetBuilder":
        self._add_element_to_parent()

        return self._parent.with_visibility(is_hidden)

    def with_table(
        self,
        left_top_corner: tuple[int, int],
        right_bottom_corner: tuple[int, int],
    ) -> "AbstractSheetBuilder":
        self._add_element_to_parent()

        return self._parent.with_table(left_top_corner, right_bottom_corner)

    def with_image(
        self,
        file_path: str,
        type_: ImageType,
        position: Optional[tuple[int, int]] = None,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> "AbstractSheetBuilder":
        self._add_element_to_parent()

        return self._parent.with_image(
            file_path=file_path,
            type_=type_,
            position=position,
            title=title,
            description=description,
        )

    def with_sheet(self) -> "AbstractSheetBuilder":
        self._add_element_to_parent()

        return self._parent.with_sheet()

    def _with_id(self, id_: str) -> "AbstractSheetBuilder":
        self._add_element_to_parent()

        return self._parent._with_id(id_)  # noqa: WPS437
