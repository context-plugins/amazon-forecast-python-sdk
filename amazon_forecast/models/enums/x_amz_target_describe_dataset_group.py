from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDatasetGroup(str, Enum):
    AMAZON_FORECAST_DESCRIBE_DATASET_GROUP = "AmazonForecast.DescribeDatasetGroup"

    __str__ = str.__str__


XAmzTargetDescribeDatasetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDatasetGroup | str, open_enum_validator(XAmzTargetDescribeDatasetGroup)
]
