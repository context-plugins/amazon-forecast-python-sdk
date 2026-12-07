from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDataset(str, Enum):
    AMAZON_FORECAST_DELETE_DATASET = "AmazonForecast.DeleteDataset"

    __str__ = str.__str__


XAmzTargetDeleteDatasetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDataset | str, open_enum_validator(XAmzTargetDeleteDataset)
]
