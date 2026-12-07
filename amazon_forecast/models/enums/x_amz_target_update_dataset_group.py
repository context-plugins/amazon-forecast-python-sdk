from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDatasetGroup(str, Enum):
    AMAZON_FORECAST_UPDATE_DATASET_GROUP = "AmazonForecast.UpdateDatasetGroup"

    __str__ = str.__str__


XAmzTargetUpdateDatasetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDatasetGroup | str, open_enum_validator(XAmzTargetUpdateDatasetGroup)
]
