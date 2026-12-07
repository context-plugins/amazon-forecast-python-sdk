from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatasetTypeVariantSuvkqc(str, Enum):
    """The dataset type."""

    TARGET_TIME_SERIES = "TARGET_TIME_SERIES"
    RELATED_TIME_SERIES = "RELATED_TIME_SERIES"
    ITEM_METADATA = "ITEM_METADATA"

    __str__ = str.__str__


DatasetTypeVariantSuvkqcOrStr: TypeAlias = Annotated[
    DatasetTypeVariantSuvkqc | str, open_enum_validator(DatasetTypeVariantSuvkqc)
]
