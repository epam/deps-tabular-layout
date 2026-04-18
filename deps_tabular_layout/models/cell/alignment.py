from typing import Optional

from ..shared import Guard, ImmutableCheck

__all__ = ["Alignment"]


class Alignment:
    horizontal = Guard[str](str, ImmutableCheck())
    vertical = Guard[str](str, ImmutableCheck())
    rotation = Guard[int](int, ImmutableCheck())

    def __init__(
        self,
        horizontal: Optional[str] = None,
        vertical: Optional[str] = None,
        rotation: Optional[int] = None,
    ) -> None:
        if horizontal is not None:
            self.horizontal = horizontal
        if vertical is not None:
            self.vertical = vertical
        if rotation is not None:
            self.rotation = rotation

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and other.horizontal == self.horizontal
            and other.vertical == self.vertical
            and other.rotation == self.rotation
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"horizontal={self.horizontal!r}, "
            + f"vertical={self.vertical!r}, "
            + f"rotation={self.rotation!r})"
        )

    def __str__(self) -> str:
        return (
            f"Alignment settings - Horizontal: {self.horizontal}, "
            + f"Vertical: {self.vertical}, Rotation: {self.rotation}"
        )
