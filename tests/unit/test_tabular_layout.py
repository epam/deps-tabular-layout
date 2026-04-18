# fmt: off
import csv
import json
from collections import defaultdict, namedtuple

from deps_tabular_layout.models import (
    AlignmentInput,
    BordersInput,
    CommentInput,
    DataType,
    FormatInput,
    ImageType,
    PositionInput,
    Sheet,
    StyleInput,
)
from deps_tabular_layout.models.events import TabularLayoutDeleted
from tests.data.excel_json_data import excel_1_example


def test_tabular_layout__add_sheet__ok(test_empty_tabular_layout, sheet_factory):
    sheet: Sheet = sheet_factory()
    sheet_builder = (
        test_empty_tabular_layout.with_sheet()
            ._with_id(sheet.id())  # ._with_id shouldn't be used for creating Tabular Layout. Here only for test purposes.
            .with_title(sheet.title)
            .with_visibility(sheet.is_hidden)
    )
    sheet_builder.build()

    assert len(test_empty_tabular_layout.sheets) == 1
    assert test_empty_tabular_layout.sheets[0] == sheet
    assert test_empty_tabular_layout.sheets[0].title == sheet.title
    assert test_empty_tabular_layout.sheets[0].is_hidden == sheet.is_hidden


def test_tabular_layout__add_sheet_and_image__ok(test_empty_tabular_layout, sheet_factory):
    sheet: Sheet = sheet_factory()
    sheet_builder = (
        test_empty_tabular_layout.with_sheet()
            ._with_id(sheet.id())  # ._with_id shouldn't be used for creating Tabular Layout. Here only for test purposes.
            .with_title(sheet.title)
            .with_visibility(sheet.is_hidden)
    )
    for image in sheet.images:
        sheet_builder = sheet_builder.with_image(
            description=image.description,
            file_path=image.file_path,
            position=(image.position.x, image.position.y),
            type_=image.type,
            title=image.title,
        )

    sheet_builder.build()

    assert len(test_empty_tabular_layout.sheets[0].images) == len(sheet.images)

    for expected_image, created_image in zip(sheet.images, test_empty_tabular_layout.sheets[0].images):
        assert expected_image.title == created_image.title
        assert expected_image.description == created_image.description
        assert expected_image.type == created_image.type
        assert expected_image.file_path == created_image.file_path
        assert expected_image.position == created_image.position


def test_tabular_layout__add_sheet_tables_and_images__ok(test_empty_tabular_layout):
    sheets = json.loads(excel_1_example)
    expected_result = namedtuple(
        "ExpectedResult",
        [
            "expected_cells_count",
            "expected_row_count",
            "expected_column_count",
        ],
    )
    expected_results = [
        expected_result(27, 8, 4),
        expected_result(7, 4, 3),
        expected_result(8, 7, 2),
        expected_result(5, 2, 4),
    ]

    created_cells = defaultdict(list)

    for sheet in sheets:
        sheet_builder = (
            test_empty_tabular_layout.with_sheet().with_title(sheet["title"]).with_visibility(sheet["is_hidden"])
        )

        for image in sheet.get("images", []):
            sheet_builder = sheet_builder.with_image(
                description=image.get("description"),
                file_path=image["file_path"],
                title=image.get("title"),
                type_=ImageType(image["type"]),
                position=(image["position"]["x"], image["position"]["y"]) if image.get("position") else None,
            )

        for table in sheet["tables"]:

            sheet_builder = sheet_builder.with_table(
                left_top_corner=(
                    table["placement"]["left_top_corner"]["x"],
                    table["placement"]["left_top_corner"]["y"],
                ),
                right_bottom_corner=(
                    table["placement"]["right_bottom_corner"]["x"],
                    table["placement"]["right_bottom_corner"]["y"],
                ),
            )
            for cell in table["cells"]:

                created_cell = sheet_builder.record_cell(
                    content=str(cell["content"]),
                    position=PositionInput(
                        relative_position=(cell["relative_position"]["x"], cell["relative_position"]["y"]),
                        absolute_position=(cell["absolute_position"]["x"], cell["absolute_position"]["y"]),
                        merge=(cell["merge"]["column_span"], cell["merge"]["row_span"]) if cell.get("merge") else None,
                    ),
                    data_type=DataType(cell["data_type"]),
                    format_=FormatInput(
                        borders=BordersInput(**cell["borders"]) if cell["borders"] else None,
                        alignment=AlignmentInput(**cell["alignment"]) if cell["alignment"] else None,
                    ),
                    comment=(
                        CommentInput(author=cell["comment"]["author"], content=cell["comment"]["content"])
                        if cell.get("comment")
                        else None
                    ),
                )

                created_cells[created_cell.table_id()].append(created_cell)

        sheet_builder.build()

    assert len(test_empty_tabular_layout.sheets[1].tables) == 3
    assert len(test_empty_tabular_layout.sheets[1].images) == 1
    assert len(test_empty_tabular_layout.sheets[0].tables) == 1
    assert len(test_empty_tabular_layout.sheets[0].images) == 0

    assert (
        len(created_cells[test_empty_tabular_layout.sheets[0].tables[0].id()])
        == expected_results[0].expected_cells_count
    )
    assert test_empty_tabular_layout.sheets[0].id == test_empty_tabular_layout.sheets[0].tables[0].sheet_id
    assert test_empty_tabular_layout.sheets[0].tables[0].row_count == expected_results[0].expected_row_count
    assert test_empty_tabular_layout.sheets[0].tables[0].column_count == expected_results[0].expected_column_count

    for table, expected_res in zip(test_empty_tabular_layout.sheets[1].tables, expected_results[1:]):
        assert len(created_cells[table.id()]) == expected_res.expected_cells_count
        assert test_empty_tabular_layout.sheets[1].id == table.sheet_id
        assert table.row_count == expected_res.expected_row_count
        assert table.column_count == expected_res.expected_column_count


def test_record_cell__all_data_written(test_empty_tabular_layout):
    builder = (
        test_empty_tabular_layout.with_sheet()
            .with_title("Check cells behaviour")
            .with_visibility(False)
            .with_table(
                left_top_corner=(0, 0),
                right_bottom_corner=(0, 0),
            )
    )

    cell = builder.record_cell(
        content="test content",
        position=PositionInput(
            relative_position=(0, 0),
            absolute_position=(0, 0),
            merge=(1, 1),
        ),
        data_type=DataType("ERROR"),
        comment=CommentInput(author="Test User", content="Test comment"),
        format_=FormatInput(
            borders=BordersInput(bottom="thin", top="thin", left="thin", right="thin"),
            alignment=AlignmentInput(horizontal="center", vertical="top", rotation=122),
            style=StyleInput(
                background_color="FFFFFF00",
                color="FFFFFF00",
                hyperlink=True,
                font_name="Aptos Narrow",
                bold=True,
                italic=True,
                font_size=str(11.0),
                underlined=True,
                strikethrough=True,
            ),
        ),
    )

    assert cell.relative_position.x == 0
    assert cell.relative_position.y == 0
    assert cell.absolute_position.x == 0
    assert cell.absolute_position.y == 0
    assert cell.merge.column_span == 1
    assert cell.merge.row_span == 1
    assert cell.data_type == DataType.ERROR
    assert cell.comment.author == "Test User"
    assert cell.comment.content == "Test comment"
    assert cell.alignment.horizontal == "center"
    assert cell.alignment.vertical == "top"
    assert cell.alignment.rotation == 122
    assert cell.borders.bottom == "thin"
    assert cell.borders.top == "thin"
    assert cell.borders.left == "thin"
    assert cell.borders.right == "thin"
    assert cell.style.background_color == "FFFFFF00"
    assert cell.style.color == "FFFFFF00"
    assert cell.style.hyperlink == True
    assert cell.style.bold == True
    assert cell.style.italic == True
    assert cell.style.underlined == True
    assert cell.style.strikethrough == True
    assert cell.style.font_name == "Aptos Narrow"
    assert cell.style.font_size == "11.0"


def test_record_cell__all_optional_is_none__no_errors(test_empty_tabular_layout):
    builder = (
        test_empty_tabular_layout.with_sheet()
            .with_title("Check cells behaviour")
            .with_visibility(False)
            .with_table(left_top_corner=(0, 0), right_bottom_corner=(0, 0))
    )

    cell = builder.record_cell(
        content="test content",
        position=PositionInput(
            relative_position=(0, 0),
            absolute_position=(0, 0),
            merge=None,
        ),
        data_type=DataType("ERROR"),
        comment=None,
        format_=FormatInput(
            borders=None,
            alignment=None,
            style=StyleInput(
                background_color=None,
                color=None,
                hyperlink=None,
                font_name=None,
                bold=None,
                italic=None,
                font_size=None,
                underlined=None,
                strikethrough=None,
            ),
        ),
    )

    assert cell.relative_position.x == 0
    assert cell.relative_position.y == 0
    assert cell.absolute_position.x == 0
    assert cell.absolute_position.y == 0
    assert cell.merge is None
    assert cell.data_type == DataType.ERROR
    assert cell.comment is None
    assert cell.alignment is None
    assert cell.borders is None
    assert cell.style.background_color is None
    assert cell.style.color is None
    assert cell.style.hyperlink is None
    assert cell.style.bold is None
    assert cell.style.italic is None
    assert cell.style.underlined is None
    assert cell.style.strikethrough is None
    assert cell.style.font_name is None
    assert cell.style.font_size is None


def test_create_tl_from_scv__ok(test_empty_tabular_layout):

    builder = (
        test_empty_tabular_layout.with_sheet()
            .with_title("Test CSV")
            .with_visibility(True)
            .with_table(left_top_corner=(0, 0), right_bottom_corner=(4, 3))
    )

    with open("./tests/data/test_table3.csv") as f:
        reader = csv.DictReader(f)

        created_cells = []

        for row_ind, row_data in enumerate(reader):
            for col_ind, col_data in enumerate(row_data.values()):
                cell = builder.record_cell(
                    content=col_data,
                    data_type=DataType.STRING,
                    position=PositionInput(
                        relative_position=(col_ind, row_ind),
                        absolute_position=(col_ind, row_ind),
                    ),
                )
                created_cells.append(cell)

    assert len(created_cells) == 20


def test_sheet_builder__add_images_to_different_sheets__ok(test_empty_tabular_layout, image_factory):
    images = image_factory.build_batch(5)
    builder = (
        test_empty_tabular_layout.with_sheet()
            .with_title("test_images 0")
            .with_visibility(True)
            .with_image(
                file_path=images[0].file_path,
                type_=images[0].type,
                position=(images[0].position.x, images[0].position.y),
                title=images[0].title,
                description=images[0].description,
            )
    )
    for ind, image in enumerate(images[1:]):
        builder = (
            builder.with_sheet()
                .with_title(f"test image {ind}")
                .with_visibility(True)
                .with_image(
                    file_path=image.file_path,
                    type_=image.type,
                    position=(image.position.x, image.position.y),
                    title=image.title,
                    description=image.description,
                )
        )

    builder.build()

    assert len(test_empty_tabular_layout.sheets) == 5
    assert sum((len(sheet.images) for sheet in test_empty_tabular_layout.sheets)) == 5


def test_iter_tables__empty_layout__no_tables(test_empty_tabular_layout):
    assert not list(test_empty_tabular_layout.iter_tables())


def test_iter_tables__single_sheet_with_tables(test_empty_tabular_layout, sheet_factory):
    sheet = sheet_factory()
    test_empty_tabular_layout.sheets.append(sheet)

    assert list(test_empty_tabular_layout.iter_tables()) == sheet.tables


def test_iter_tables__multiple_sheets_with_tables(test_empty_tabular_layout, sheet_factory):
    sheets = [sheet_factory() for _ in range(5)]
    test_empty_tabular_layout.sheets.extend(sheets)

    assert list(test_empty_tabular_layout.iter_tables()) == [
        table for sheet in sheets for table in sheet.tables
    ]

def test_delete_tabular_layout__event_added(test_empty_tabular_layout):
    test_empty_tabular_layout.delete()

    assert test_empty_tabular_layout.events
    assert isinstance(test_empty_tabular_layout.events[-1], TabularLayoutDeleted)
# fmt: on
