from pydantic import Field

from deps_tabular_layout.models import (
    CellProperties,
    EntityId,
    ParsingType,
    TabularLayout,
    TenantId,
)

from .base_serializer import *
from .sheet import SerializedSheet

__all__ = ["SerializedTabularLayout"]


class SerializedTabularLayout(ConfiguredBaseSerializer):
    id: str
    parsing_type: str = Field(..., alias="parsingType")
    sheets: list[SerializedSheet]
    extracted_properties: list[str] = Field(..., alias="extractedProperties")

    @classmethod
    def from_model(cls, tabular_layout: TabularLayout) -> "SerializedTabularLayout":
        return cls(
            id=tabular_layout.id(),
            parsing_type=tabular_layout.parsing_type.name,
            sheets=[SerializedSheet.from_model(sheet) for sheet in tabular_layout.sheets],
            extracted_properties=[prop.name for prop in tabular_layout.extracted_properties],
        )

    def to_model(self, tenant_id: str) -> TabularLayout:
        return TabularLayout(
            id_=EntityId(self.id),
            tenant_id=TenantId(tenant_id),
            parsing_type=ParsingType(self.parsing_type),
            sheets=[sheet.to_model() for sheet in self.sheets],
            extracted_properties=[CellProperties(prop) for prop in self.extracted_properties],
        )
