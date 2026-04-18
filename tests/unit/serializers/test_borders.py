from deps_tabular_layout.serializers import SerializedBorders


def test_borders__ok(borders_factory):
    borders = borders_factory()

    serialized_borders = SerializedBorders.from_model(borders)

    assert borders == serialized_borders.to_model()


def test_borders__optional_fields_are_none__no_errors(borders_factory):
    borders = borders_factory(top=None, bottom=None, left=None, right=None)

    serialized_borders = SerializedBorders.from_model(borders)

    assert borders == serialized_borders.to_model()
