from typing import Optional

from ..shared import Guard, ImmutableCheck

__all__ = ["Borders"]


class Borders:
    top = Guard[str](str, ImmutableCheck())
    bottom = Guard[str](str, ImmutableCheck())
    left = Guard[str](str, ImmutableCheck())
    right = Guard[str](str, ImmutableCheck())

    def __init__(
        self,
        top: Optional[str] = None,
        bottom: Optional[str] = None,
        left: Optional[str] = None,
        right: Optional[str] = None,
    ) -> None:
        if top is not None:
            self.top = top
        if bottom is not None:
            self.bottom = bottom
        if left is not None:
            self.left = left
        if right is not None:
            self.right = right

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)  # noqa: WPS222
            and other.top == self.top
            and other.bottom == self.bottom
            and other.left == self.left
            and other.right == self.right
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"top={self.top!r}, "
            + f"bottom={self.bottom!r}, "
            + f"left={self.left!r}, "
            + f"right={self.right!r})"
        )

    def __str__(self) -> str:
        return f"Borders - Top: {self.top}, Bottom: {self.bottom}, Left: {self.left}, Right: {self.right}"
