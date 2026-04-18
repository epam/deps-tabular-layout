from deps_tabular_layout.serializers import SerializedComment


def test_comment(comment_factory):
    comment = comment_factory()

    serialized_comment = SerializedComment.from_model(comment)

    assert comment == serialized_comment.to_model()
