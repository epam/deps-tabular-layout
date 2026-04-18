# fmt: off
import csv
import json
from collections import defaultdict

from deps_tabular_layout.models import (
    AlignmentInput,
    BordersInput,
    CommentInput,
    DataType,
    FormatInput,
    ImageType,
    ParsingType,
    PositionInput,
    StyleInput,
    TabularLayoutFactory,
)
from tests.data.excel_json_data import excel_1_example, excel_2_example


def test_create_tabular_layout():
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.EXCEL
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    assert tl


def test_add_sheet_to_tabular_layout():
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.EXCEL
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    builder = (
        tl.with_sheet()
            .with_title("Sheet title 1")
            .with_visibility(True)
        .with_sheet()
            .with_title("Sheet title 2")
            .with_visibility(False)
    )

    builder.build()

    assert tl.sheets
    assert len(tl.sheets) == 2
    assert tl.sheets[0].title == "Sheet title 1"
    assert tl.sheets[1].title == "Sheet title 2"
    assert tl.sheets[0].is_hidden is True
    assert tl.sheets[1].is_hidden is False


def test_add_images_to_sheet():
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.EXCEL
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    builder = (
        tl.with_sheet()
            .with_title("Test title")
            .with_visibility(True)
            .with_image(
                file_path="test/file_path1",
                type_=ImageType.CHART,
                position=(12, 12),
                title="Image title 1",
                description="Just description 1",
            )
            .with_image(
                file_path="test/file_path2",
                type_=ImageType.PICTURE,
                position=(15, 15),
                title="Image title 2",
                description="Just description 2",
            )
    )
    builder.build()

    assert tl.sheets[0].images
    assert len(tl.sheets[0].images) == 2


def test_add_tables_to_sheet():
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.EXCEL
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    builder = (
        tl.with_sheet()
            .with_title("Sheet title 1")
            .with_visibility(True)
            .with_table(left_top_corner=(0, 0), right_bottom_corner=(0, 0))
    )

    builder.record_cell(
        content="test content 1",
        data_type=DataType.STRING,
        position=PositionInput(relative_position=(0, 0), absolute_position=(0, 0)),
    )

    builder = builder.with_table(left_top_corner=(2, 2), right_bottom_corner=(3, 3))
    builder.record_cell(
        content="test content 2",
        data_type=DataType.FORMULA,
        position=PositionInput(relative_position=(0, 0), absolute_position=(2, 2), merge=(2, 2)),
    )

    builder.build()

    assert tl.sheets[0].tables
    assert len(tl.sheets[0].tables) == 2


def test__create_tl__from_csv():
    """Example of creating Tabular Layout from CSV file.
    CSV file has next structure:

    Column1,Column2,Column3,Column4,Column5
    A1,B1,C1,D1,E1
    A2,B2,C2,D2,E2
    A3,B3,C3,D3,E3
    A4,B4,C4,D4,E4
    """
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.CSV
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    builder = (
        tl.with_sheet()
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


def test_create_tl_from_json__ok():
    """
    Example of creating Tabular Layout from JSON file.
    JSON file represents excel table with next structure:

    | Row1Col1 | Row1Col2 | Row1Col3 | Row1Col4 |
    | Row2Col1 | Row2Col2 | Row2Col3 | Row2Col4 |
    | Row3Col1 | Row3Col2 | Row3Col3 | Row3Col4 |
    | Row4Col1 | Row4Col2 | Row4Col3 | Row4Col4 |
    """
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.EXCEL
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    sheet_data = json.loads(excel_2_example)[0]

    builder = (
        tl.with_sheet()
            .with_title(sheet_data["title"])
            .with_visibility(sheet_data["is_hidden"])
    )

    created_cells = defaultdict(list)

    for table in sheet_data["tables"]:
        builder = builder.with_table(left_top_corner=(0, 0), right_bottom_corner=(3, 3))

        for cell in table["cells"]:
            created_cell = builder.record_cell(
                content=cell["content"],
                position=PositionInput(
                    relative_position=(cell["relative_position"]["x"], cell["relative_position"]["y"]),
                    absolute_position=(cell["absolute_position"]["x"], cell["absolute_position"]["y"]),
                    merge=(cell["merge"]["column_span"], cell["merge"]["row_span"]) if cell["merge"] else None,
                ),
                data_type=DataType.STRING,
                comment=(
                    CommentInput(
                        author=cell["comment"]["author"],
                        content=cell["comment"]["content"],
                    )
                    if cell.get("comment")
                    else None
                ),
                format_=FormatInput(
                    style=(
                        StyleInput(
                            background_color=cell["style"].get("background_color"),
                            color=cell["style"].get("color"),
                            hyperlink=cell["style"].get("hyperlink"),
                            bold=cell["style"].get("bold"),
                            italic=cell["style"].get("italic"),
                            font_name=cell["style"].get("font_name"),
                            font_size=cell["style"].get("font_size"),
                            underlined=cell["style"].get("underlined"),
                            strikethrough=cell["style"].get("strikethrough"),
                        )
                        if cell.get("style")
                        else None
                    ),
                    alignment=(
                        AlignmentInput(
                            horizontal=cell["alignment"].get("horizontal"),
                            vertical=cell["alignment"].get("vertical"),
                            rotation=cell["alignment"].get("rotation"),
                        )
                        if cell.get("alignment")
                        else None
                    ),
                    borders=(
                        BordersInput(
                            top=cell["borders"].get("top"),
                            bottom=cell["borders"].get("bottom"),
                            left=cell["borders"].get("left"),
                            right=cell["borders"].get("right"),
                        )
                        if cell.get("borders")
                        else None
                    ),
                ),
            )

            created_cells[created_cell.table_id].append(created_cell)

    builder.build()

    assert len(created_cells[tl.sheets[0].tables[0].id]) == 16


def test_create_tl_from_json_2__ok():
    """
    Example of creating Tabular Layout from JSON file.
    JSON file represents excel table with next structure in /tests/data/test_excel_table.png
    """
    document_id = "test_document_id"
    tenant_id = "test_tenant_id"
    parsing_type = ParsingType.EXCEL
    extracted_properties = []

    tl = TabularLayoutFactory.make_empty_layout(
        document_id=document_id, tenant_id=tenant_id, parsing_type=parsing_type, extracted_props=extracted_properties
    )

    data = json.loads(excel_1_example)

    created_cells = defaultdict(list)

    builder = tl.with_sheet()

    for ind, sheet in enumerate(data):
        if ind == 0:
            builder = (
                builder.with_title(sheet["title"])
                .with_visibility(sheet["is_hidden"])
            )
        else:
            builder = (
                builder.with_sheet()
                    .with_title(sheet["title"])
                    .with_visibility(sheet["is_hidden"])
                )

        for image in sheet.get("images", []):
            builder = builder.with_image(
                file_path=image["file_path"],
                type_=ImageType(image["type"]),
                position=(image["position"]["x"], image["position"]["y"]) if image.get("position") else None,
                title=image.get("title"),
                description=image.get("description"),
            )

        for table in sheet["tables"]:
            builder = builder.with_table(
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
                created_cell = builder.record_cell(
                    content=cell["content"],
                    position=PositionInput(
                        relative_position=(cell["relative_position"]["x"], cell["relative_position"]["y"]),
                        absolute_position=(cell["absolute_position"]["x"], cell["absolute_position"]["y"]),
                        merge=(cell["merge"]["column_span"], cell["merge"]["row_span"]) if cell["merge"] else None,
                    ),
                    data_type=DataType.STRING,
                    comment=(
                        CommentInput(
                            author=cell["comment"]["author"],
                            content=cell["comment"]["content"],
                        )
                        if cell.get("comment")
                        else None
                    ),
                    format_=FormatInput(
                        style=(
                            StyleInput(
                                background_color=cell["style"].get("background_color"),
                                color=cell["style"].get("color"),
                                hyperlink=cell["style"].get("hyperlink"),
                                bold=cell["style"].get("bold"),
                                italic=cell["style"].get("italic"),
                                font_name=cell["style"].get("font_name"),
                                font_size=cell["style"].get("font_size"),
                                underlined=cell["style"].get("underlined"),
                                strikethrough=cell["style"].get("strikethrough"),
                            )
                            if cell.get("style")
                            else None
                        ),
                        alignment=(
                            AlignmentInput(
                                horizontal=cell["alignment"].get("horizontal"),
                                vertical=cell["alignment"].get("vertical"),
                                rotation=cell["alignment"].get("rotation"),
                            )
                            if cell.get("alignment")
                            else None
                        ),
                        borders=(
                            BordersInput(
                                top=cell["borders"].get("top"),
                                bottom=cell["borders"].get("bottom"),
                                left=cell["borders"].get("left"),
                                right=cell["borders"].get("right"),
                            )
                            if cell.get("borders")
                            else None
                        ),
                    ),
                )

                created_cells[created_cell.table_id].append(created_cell)

    builder.build()

    assert len(tl.sheets) == 2
    assert len(tl.sheets[0].tables + tl.sheets[1].tables) == 4
    assert len(tl.sheets[0].images + tl.sheets[1].images) == 1
    assert sum((len(values) for values in created_cells.values())) == 47
# fmt: on
