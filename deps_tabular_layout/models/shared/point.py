from .guards import Guard, ImmutableCheck, RangeCheck

__all__ = ["Point"]


class Point:
    x = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    y = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(x={self.x}, y={self.y})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.x == other.x and self.y == other.y
