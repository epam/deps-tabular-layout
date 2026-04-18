from abc import ABC, abstractmethod
from typing import Any, Optional

__all__ = ["AbstractBuilder"]


class AbstractBuilder(ABC):
    def __init__(self, *, parent: Optional[Any] = None):
        self._parent = parent

    def build(self) -> Any:
        if self._parent:
            self._add_to_parent()
            return self._parent.build() if isinstance(self._parent, AbstractBuilder) else self._build()

        return self._build()

    @abstractmethod
    def _add_to_parent(self) -> None:
        pass

    def _ensure_field_not_set(self, field_name: str) -> None:
        if getattr(self, field_name) is None:
            return
        raise RuntimeError(f"Element: {field_name.lstrip('_')} in {self.__class__} has already defined.")

    def _check_parent(self) -> None:
        if self._parent is None:
            raise AttributeError("Method not available.")

    def _add_element_to_parent(self) -> None:
        self._check_parent()
        self._add_to_parent()

    @abstractmethod
    def _build(self) -> Any:
        pass
