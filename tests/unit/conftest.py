from random import choice, randint, sample
from uuid import uuid4

import pytest

from deps_tabular_layout.models import (
    CellProperties,
    ParsingType,
    TabularLayout,
    TabularLayoutFactory,
)


@pytest.fixture
def test_parsing_type() -> ParsingType:
    return choice([ParsingType.EXCEL, ParsingType.CSV])


@pytest.fixture
def test_extracted_props() -> list[CellProperties]:
    props = list(CellProperties)
    return sample(props, k=randint(1, len(props)))


@pytest.fixture
def test_empty_tabular_layout(test_parsing_type, test_extracted_props) -> TabularLayout:
    return TabularLayoutFactory.make_empty_layout(
        document_id=uuid4().hex,
        tenant_id=uuid4().hex,
        parsing_type=test_parsing_type,
        extracted_props=test_extracted_props,
    )
