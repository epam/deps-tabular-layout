from enum import StrEnum

__all__ = ["DataType"]


class DataType(StrEnum):
    STRING = "STRING"
    NUMERIC = "NUMERIC"
    BOOL = "BOOL"
    FORMULA = "FORMULA"
    ERROR = "ERROR"
    OTHER = "OTHER"
