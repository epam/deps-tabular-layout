from ..shared import Guard, ImmutableCheck

__all__ = ["MergeInfo"]


class MergeInfo:
    column_span = Guard[int](int, ImmutableCheck())
    row_span = Guard[int](int, ImmutableCheck())

    def __init__(self, column_span: int, row_span: int) -> None:
        self.column_span = column_span
        self.row_span = row_span

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and other.column_span == self.column_span
            and other.row_span == self.row_span
        )

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(column_span={self.column_span!r}, row_span={self.row_span!r})"

    def __str__(self) -> str:
        return f"Merge spanning {self.column_span} columns and {self.row_span} rows."
