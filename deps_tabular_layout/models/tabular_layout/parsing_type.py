from enum import StrEnum

__all__ = ["ParsingType"]


class ParsingType(StrEnum):
    EXCEL = "EXCEL"
    CSV = "CSV"

    CUSTOM = "CUSTOM"
