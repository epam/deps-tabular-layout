# fmt: off
import pytest

from deps_tabular_layout.models import SheetBuilder


def test_sheet_builder__ok():
    builder = (
        SheetBuilder()
            ._with_id("test_id")
            .with_title("test_title")
            .with_visibility(True)
    )
    
    sheet = builder.build()

    assert sheet.id() == "test_id"
    assert sheet.title == "test_title"
    assert sheet.is_hidden == True


def test_sheet_builder__no_parent_error():
    with pytest.raises(AttributeError):
        builder = (
            SheetBuilder()
                ._with_id("test_id")
                .with_title("test_title")
                .with_visibility(True)
                .with_sheet()
        )    
# fmt: on
