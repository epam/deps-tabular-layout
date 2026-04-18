from deps_tabular_layout.serializers import SerializedMergeInfo


def test_merge_info(merge_info_factory):
    merge_info = merge_info_factory()

    serialized_merge_info = SerializedMergeInfo.from_model(merge_info)

    assert merge_info == serialized_merge_info.to_model()
