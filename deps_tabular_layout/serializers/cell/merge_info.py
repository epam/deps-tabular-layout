from pydantic import Field

from deps_tabular_layout.models import MergeInfo

from ..base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedMergeInfo"]


class SerializedMergeInfo(ConfiguredBaseSerializer):
    column_span: int = Field(..., alias="columnSpan")
    row_span: int = Field(..., alias="rowSpan")

    @classmethod
    def from_model(cls, model: MergeInfo) -> "SerializedMergeInfo":
        return cls(
            column_span=model.column_span,
            row_span=model.row_span,
        )

    def to_model(self) -> MergeInfo:
        return MergeInfo(
            column_span=self.column_span,
            row_span=self.row_span,
        )
