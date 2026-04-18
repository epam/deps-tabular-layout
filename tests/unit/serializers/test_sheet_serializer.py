from deps_tabular_layout.serializers import SerializedSheet


def test_sheet_serializer__ok(sheet_factory):
    sheet = sheet_factory()

    serialized_sheet = SerializedSheet.from_model(sheet)
    restored_model = SerializedSheet.to_model(serialized_sheet)

    assert sheet == restored_model
    assert sheet.title == restored_model.title
    assert sheet.is_hidden == restored_model.is_hidden
    assert [table for table in sheet.tables] == [table for table in restored_model.tables]
    assert [image for image in sheet.images] == [image for image in restored_model.images]
