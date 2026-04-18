from deps_tabular_layout.models import Comment

from ..base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedComment"]


class SerializedComment(ConfiguredBaseSerializer):
    author: str
    content: str

    @classmethod
    def from_model(cls, comment: Comment) -> "SerializedComment":
        return cls(
            author=comment.author,
            content=comment.content,
        )

    def to_model(self) -> Comment:
        return Comment(
            author=self.author,
            content=self.content,
        )
