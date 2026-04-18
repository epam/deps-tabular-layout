from deps_tabular_layout.serializers import SerializedAlignment


def test_alignment__ok(alignment_factory):
    alignment = alignment_factory()

    serialized_alignment = SerializedAlignment.from_model(alignment)

    assert alignment == serialized_alignment.to_model()


def test_alignment__optional_fields_are_none__no_errors(alignment_factory):
    alignment = alignment_factory(horizontal=None, vertical=None, rotation=None)

    serialized_alignment = SerializedAlignment.from_model(alignment)

    assert alignment == serialized_alignment.to_model()
