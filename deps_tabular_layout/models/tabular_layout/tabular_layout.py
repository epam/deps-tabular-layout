import logging
from typing import Generator, Optional

from ..events import TabularLayoutDeleted
from ..shared import EntityId, Guard, ImmutableCheck, TenantId
from .cell_properties import CellProperties
from .parsing_type import ParsingType
from .sheet import Sheet, SheetBuilder, Table

__all__ = ["TabularLayout"]


class TabularLayout:
    id = Guard[EntityId](EntityId, ImmutableCheck())
    tenant_id = Guard[TenantId](TenantId, ImmutableCheck())
    parsing_type = Guard[ParsingType](ParsingType, ImmutableCheck())
    sheets = Guard[list](list, ImmutableCheck())
    extracted_properties = Guard[list](list, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        tenant_id: TenantId,
        parsing_type: ParsingType,
        sheets: list[Sheet],
        extracted_properties: list[CellProperties],
        events: Optional[list] = None,
    ) -> None:
        self.id = id_
        self.tenant_id = tenant_id
        self.parsing_type = parsing_type
        self.sheets = sheets
        self.extracted_properties = extracted_properties

        self._events = [] if events is None else events

        self._logger = logging.getLogger(self.__class__.__name__)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and other.id == self.id

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            + f"id={self.id!r}, "
            + f"tenant_id={self.tenant_id!r}, "
            + f"parsing_type={self.parsing_type!r}, "
            + f"sheets={self.sheets!r}, "
            + f"extracted_properties={self.extracted_properties!r})"
        )

    def __str__(self) -> str:
        return (
            f"Tabular Layout for Tenant ID {self.tenant_id} with "
            + f"{len(self.sheets)} sheets and "
            + f"{len(self.extracted_properties)} extracted properties, "
            + f"parsed using {self.parsing_type} method."
        )

    @property
    def events(self) -> list:
        return self._events

    def iter_tables(self) -> Generator[Table, None, None]:
        for sheet in self.sheets:
            yield from sheet.tables

    def with_sheet(self) -> SheetBuilder:
        return self._SheetBuilder(parent=self)

    def delete(self) -> None:
        self._events.append(TabularLayoutDeleted(self.id()))

    def _add_sheet(self, sheet: Sheet) -> None:
        self.sheets.append(sheet)

    class _SheetBuilder(SheetBuilder):
        def _add_to_parent(self) -> None:
            self._parent._add_sheet(self._build())  # noqa: WPS437
