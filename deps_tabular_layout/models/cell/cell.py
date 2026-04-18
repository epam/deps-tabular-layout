from typing import Optional

from ..shared import EntityId, Guard, ImmutableCheck, Point
from .alignment import Alignment
from .borders import Borders
from .comment import Comment
from .data_type import DataType
from .merge_info import MergeInfo
from .style import Style

__all__ = ["Cell"]


class Cell:  # noqa: WPS230
    id = Guard[EntityId](EntityId, ImmutableCheck())
    table_id = Guard[EntityId](EntityId, ImmutableCheck())
    content = Guard[str](str, ImmutableCheck())
    data_type = Guard[DataType](DataType, ImmutableCheck())

    relative_position = Guard[Point](Point, ImmutableCheck())
    absolute_position = Guard[Point](Point, ImmutableCheck())
    merge = Guard[MergeInfo](MergeInfo, ImmutableCheck())

    style = Guard[Style](Style, ImmutableCheck())
    comment = Guard[Comment](Comment, ImmutableCheck())
    alignment = Guard[Alignment](Alignment, ImmutableCheck())
    borders = Guard[Borders](Borders, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        table_id: EntityId,
        content: str,
        relative_position: Point,
        absolute_position: Point,
        data_type: DataType = DataType.STRING,
        merge: Optional[MergeInfo] = None,
        style: Optional[Style] = None,
        comment: Optional[Comment] = None,
        alignment: Optional[Alignment] = None,
        borders: Optional[Borders] = None,
    ) -> None:
        self.id = id_
        self.table_id = table_id
        self.content = content
        self.relative_position = relative_position
        self.absolute_position = absolute_position
        self.data_type = data_type

        if merge is not None:
            self.merge = merge
        if style is not None:
            self.style = style
        if comment is not None:
            self.comment = comment
        if alignment is not None:
            self.alignment = alignment
        if borders is not None:
            self.borders = borders

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and other.id == self.id

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"id={self.id!r}, "
            + f"table_id={self.table_id!r}, "
            + f"content={self.content!r}, "
            + f"relative_position={self.relative_position!r}, "
            + f"absolute_position={self.absolute_position!r}, "
            + f"data_type={self.data_type!r}, "
            + f"merge={self.merge!r}, "
            + f"style={self.style!r}, "
            + f"comment={self.comment!r}, "
            + f"alignment={self.alignment!r}, "
            + f"borders={self.borders!r})"
        )

    def __str__(self) -> str:
        details = [
            f"Content: '{self.content}'",
            f"Position: {self.absolute_position} (relative: {self.relative_position})",
            f"Data Type: {self.data_type}",
        ]
        if self.merge:
            details.append(f"Merge Info: {self.merge}")
        if self.style:
            details.append(f"Style: {self.style}")
        if self.comment:
            details.append(f"Comment: {self.comment}")
        if self.alignment:
            details.append(f"Alignment: {self.alignment}")
        if self.borders:
            details.append(f"Borders: {self.borders}")
        details_str = ", ".join(details)
        return f"Cell Details - {details_str}"
