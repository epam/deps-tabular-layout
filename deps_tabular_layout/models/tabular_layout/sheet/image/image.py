from typing import Optional

from ....shared import EntityId, Guard, ImmutableCheck, Point
from .image_type import ImageType

__all__ = ["Image"]


class Image:
    id = Guard[EntityId](EntityId, ImmutableCheck())
    file_path = Guard[str](str, ImmutableCheck())
    type = Guard[ImageType](ImageType, ImmutableCheck())
    position = Guard[Point](Point, ImmutableCheck())
    title = Guard[str](str, ImmutableCheck())
    description = Guard[str](str, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        file_path: str,
        type_: ImageType,
        position: Optional[Point] = None,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> None:
        self.id = id_
        self.file_path = file_path
        self.type = type_

        if position is not None:
            self.position = position

        if title is not None:
            self.title = title

        if description is not None:
            self.description = description

    def __eq__(self, other: object) -> bool:
        if isinstance(other, self.__class__):
            return (
                other.id == self.id  # noqa: WPS222
                and other.file_path == self.file_path
                and other.type == self.type
                and other.position == self.position
                and other.title == self.title
                and other.description == self.description
            )
        return False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"id={self.id!r}, "
            + f"file_path={self.file_path!r}, "
            + f"type={self.type!r}, "
            + f"position={self.position!r}, "
            + f"title={self.title!r}, "
            + f"description={self.description!r})"
        )

    def __str__(self) -> str:
        description = f" - {self.description}"
        title = f" titled '{self.title}'"
        position = f" at {self.position}"
        return f"Image{title} of type {self.type}{position}{description}, stored at '{self.file_path}'."
