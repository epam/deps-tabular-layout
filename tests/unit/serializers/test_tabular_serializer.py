from deps_tabular_layout.serializers import SerializedTabularLayout


def test_tabular_layout(tabular_layout_factory):
    tl = tabular_layout_factory()

    serialized_tl = SerializedTabularLayout.from_model(tl)
    restored_model = serialized_tl.to_model(tl.tenant_id())

    assert tl == restored_model
    assert tl.sheets == tl.sheets
