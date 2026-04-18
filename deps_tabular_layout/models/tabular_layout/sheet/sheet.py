from ...shared import EntityId, Guard, ImmutableCheck
from .image import Image
from .table import Table

__all__ = ["Sheet"]


class Sheet:
    id = Guard[EntityId](EntityId, ImmutableCheck())
    title = Guard[str](str, ImmutableCheck())
    is_hidden = Guard[bool](bool, ImmutableCheck())
    tables = Guard[list](list, ImmutableCheck())
    images = Guard[list](list, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        title: str,
        is_hidden: bool,
        tables: list[Table],
        images: list[Image],
    ) -> None:
        self._id = id_
        self._title = title
        self._is_hidden = is_hidden
        self._tables = tables
        self._images = images

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and other._id == self._id  # noqa: WPS437

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"id={self._id!r}, "
            + f"title={self._title!r}, "
            + f"is_hidden={self._is_hidden!r}, "
            + f"tables={self._tables!r}, "
            + f"images={self._images!r})"
        )

    def __str__(self) -> str:
        hidden_status = "hidden" if self._is_hidden else "visible"
        return (
            f"Sheet '{self._title}' (ID: {self._id}), "
            + f"Status: {hidden_status}, "
            + f"contains {len(self._tables)} tables and "
            + f"{len(self._images)} images."
        )
