from pytest_factoryboy import register

from tests.factories import (
    AlignmentFactory,
    BordersFactory,
    CellFactory,
    CommentFactory,
    ImageFactory,
    MergeInfoFactory,
    PointFactory,
    SheetFactory,
    StyleFactory,
    TableFactory,
    TabularLayoutFactory,
)

register(PointFactory)
register(ImageFactory)
register(TableFactory)
register(SheetFactory)
register(TabularLayoutFactory)
register(CellFactory)
register(CommentFactory)
register(AlignmentFactory)
register(BordersFactory)
register(MergeInfoFactory)
register(StyleFactory)
