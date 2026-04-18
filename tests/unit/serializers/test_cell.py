from deps_tabular_layout.serializers import SerializedCell


def test_cell__ok(cell_factory):
    cell = cell_factory()

    serialized_cell = SerializedCell.from_model(cell)
    restored_cell = serialized_cell.to_model()
    assert cell == restored_cell
    assert cell.table_id == restored_cell.table_id
    assert cell.data_type == restored_cell.data_type
    assert cell.relative_position == restored_cell.relative_position
    assert cell.absolute_position == restored_cell.absolute_position
    assert cell.merge == restored_cell.merge
    assert cell.style == restored_cell.style
    assert cell.comment == restored_cell.comment
    assert cell.alignment == restored_cell.alignment
    assert cell.borders == restored_cell.borders


def test_cell__optional_fields_are_none__no_errors(cell_factory):
    cell = cell_factory(
        merge=None,
        style=None,
        comment=None,
        alignment=None,
        borders=None,
    )

    serialized_cell = SerializedCell.from_model(cell)
    restored_cell = serialized_cell.to_model()
    assert cell == restored_cell
    assert cell.table_id == restored_cell.table_id
    assert cell.data_type == restored_cell.data_type
    assert cell.relative_position == restored_cell.relative_position
    assert cell.absolute_position == restored_cell.absolute_position
    assert cell.merge == restored_cell.merge
    assert cell.style == restored_cell.style
    assert cell.comment == restored_cell.comment
    assert cell.alignment == restored_cell.alignment
    assert cell.borders == restored_cell.borders
