from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDatasetGroup(str, Enum):
    AMAZON_FORECAST_DELETE_DATASET_GROUP = "AmazonForecast.DeleteDatasetGroup"

    __str__ = str.__str__


XAmzTargetDeleteDatasetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDatasetGroup | str, open_enum_validator(XAmzTargetDeleteDatasetGroup)
]
