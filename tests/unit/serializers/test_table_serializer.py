from deps_tabular_layout.serializers import SerializedTable


def test_table__ok(table_factory):
    table = table_factory()

    serialized_table = SerializedTable.from_model(table)

    assert table == SerializedTable.to_model(serialized_table)
