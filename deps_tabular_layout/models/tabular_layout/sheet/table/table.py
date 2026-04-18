from ....shared import EntityId, Guard, ImmutableCheck, Point

__all__ = ["Table"]


class Table:
    id = Guard[EntityId](EntityId, ImmutableCheck())
    sheet_id = Guard[EntityId](EntityId, ImmutableCheck())
    column_count = Guard[int](int, ImmutableCheck())
    row_count = Guard[int](int, ImmutableCheck())
    placement = Guard[tuple](tuple, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        sheet_id: EntityId,
        column_count: int,
        row_count: int,
        placement: tuple[Point, Point],
    ) -> None:
        self.id = id_
        self.sheet_id = sheet_id
        self.column_count = column_count
        self.row_count = row_count
        self.placement = placement

    def __eq__(self, other: object) -> bool:
        if isinstance(other, self.__class__):
            return (
                other.id == self.id  # noqa: WPS222
                and other.sheet_id == self.sheet_id
                and other.column_count == self.column_count
                and other.row_count == self.row_count
                and other.placement == self.placement
            )
        return False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"id={self.id!r}, "
            + f"sheet_id={self.sheet_id!r}, "
            + f"column_count={self.column_count!r}, "
            + f"row_count={self.row_count!r}, "
            + f"placement={self.placement!r})"
        )

    def __str__(self) -> str:
        return (
            f"Table ID {self.id} on Sheet ID {self.sheet_id}, "
            + f"{self.column_count} columns by {self.row_count} rows, "
            + f"placed from {self.placement[0]} to {self.placement[1]}."
        )
