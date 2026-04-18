from deps_tabular_layout.serializers import SerializedStyle


def test_style__ok(style_factory):
    style = style_factory()

    serialized_style = SerializedStyle.from_model(style)

    assert style == serialized_style.to_model()


def test_style__optional_fields_are_none__no_errors(style_factory):
    style = style_factory(
        background_color=None,
        color=None,
        hyperlink=None,
        bold=None,
        italic=None,
        font_name=None,
        font_size=None,
        underlined=None,
        strikethrough=None,
    )

    serialized_style = SerializedStyle.from_model(style)

    assert style == serialized_style.to_model()
