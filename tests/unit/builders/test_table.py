import pytest

from deps_tabular_layout.models import EntityId, PositionInput, TableBuilder
from deps_tabular_layout.models.shared import IllegalArgumentError


def test_table_builder__ok():
    builder = TableBuilder(left_top_corner=(0, 0), right_bottom_corner=(0, 0))

    builder.record_cell(
        content="test_content",
        position=PositionInput(
            relative_position=(0, 0),
            absolute_position=(0, 0),
        ),
    )

    builder._sheet_id = EntityId()

    table = builder.build()

    assert table.id


def test_table_builder_with_id__ok():
    builder = TableBuilder(left_top_corner=(0, 0), right_bottom_corner=(0, 0))._with_id("test_id")

    builder.record_cell(
        content="test_content",
        position=PositionInput(
            relative_position=(0, 0),
            absolute_position=(0, 0),
        ),
    )

    builder._sheet_id = EntityId()

    table = builder.build()

    assert table.id() == "test_id"


def test_table_builder__no_parent__error():
    builder = TableBuilder(left_top_corner=(0, 0), right_bottom_corner=(0, 0))

    builder.record_cell(
        content="test_content",
        position=PositionInput(
            relative_position=(0, 0),
            absolute_position=(0, 0),
        ),
    )

    builder._sheet_id = EntityId()

    with pytest.raises(AttributeError):
        builder.with_table(left_top_corner=(0, 0), right_bottom_corner=(0, 0))


@pytest.mark.parametrize("point,error", [((1, 0), RuntimeError), ((-1, 0), IllegalArgumentError)])
def test_table_builder__invalid_table_placement__error(point, error):
    with pytest.raises(error):
        builder = TableBuilder(left_top_corner=point, right_bottom_corner=(0, 0))._with_id("test_id")
