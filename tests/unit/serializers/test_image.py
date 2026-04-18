from deps_tabular_layout.serializers import SerializedImage


def test_serialized_image__ok(image_factory):
    image = image_factory()

    serialized_image = SerializedImage.from_model(image)

    assert image == SerializedImage.to_model(serialized_image)


def test_serialized_image__with_optional_fields_are_none__no_errors(image_factory):
    image = image_factory(title=None, position=None, description=None)

    serialized_image = SerializedImage.from_model(image)

    assert image == SerializedImage.to_model(serialized_image)
