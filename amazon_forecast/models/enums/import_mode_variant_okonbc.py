from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportModeVariantOkonbc(str, Enum):
    """The import mode of the dataset import job, FULL or INCREMENTAL."""

    FULL = "FULL"
    INCREMENTAL = "INCREMENTAL"

    __str__ = str.__str__


ImportModeVariantOkonbcOrStr: TypeAlias = Annotated[
    ImportModeVariantOkonbc | str, open_enum_validator(ImportModeVariantOkonbc)
]
