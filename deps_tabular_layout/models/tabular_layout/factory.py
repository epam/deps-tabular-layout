from typing import Optional

from ..shared import EntityId, TenantId
from .cell_properties import CellProperties
from .parsing_type import ParsingType
from .tabular_layout import TabularLayout

__all__ = ["TabularLayoutFactory"]


class TabularLayoutFactory:
    @staticmethod
    def make_empty_layout(
        document_id: str,
        tenant_id: str,
        parsing_type: ParsingType,
        extracted_props: Optional[list[CellProperties]] = None,
    ) -> TabularLayout:
        return TabularLayout(
            id_=EntityId(document_id),
            tenant_id=TenantId(tenant_id),
            sheets=[],
            parsing_type=parsing_type,
            extracted_properties=extracted_props or [],
        )
