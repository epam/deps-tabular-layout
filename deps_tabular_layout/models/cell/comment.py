from ..shared import Guard, ImmutableCheck

__all__ = ["Comment"]


class Comment:
    author = Guard[str](str, ImmutableCheck())
    content = Guard[str](str, ImmutableCheck())

    def __init__(self, author: str, content: str) -> None:
        self.author = author
        self.content = content

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and other.author == self.author and other.content == self.content

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(author={self.author!r}, content={self.content!r})"

    def __str__(self) -> str:
        return f'Comment by {self.author}: "{self.content}"'
