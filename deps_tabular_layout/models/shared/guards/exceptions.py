from deps_tabular_layout.exceptions import BaseTabularLayoutError

__all__ = ["IllegalArgumentError"]


class IllegalArgumentError(BaseTabularLayoutError):
    code = "illegal_argument"
