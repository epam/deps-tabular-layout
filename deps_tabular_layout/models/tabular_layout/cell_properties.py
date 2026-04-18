from enum import StrEnum

__all__ = ["CellProperties"]


class CellProperties(StrEnum):
    STYLING = "STYLING"
    ALIGNMENT = "ALIGNMENT"
    COMMENTS = "COMMENTS"
    BORDERS = "BORDERS"
