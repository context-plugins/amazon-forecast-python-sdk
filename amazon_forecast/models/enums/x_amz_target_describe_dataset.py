from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDataset(str, Enum):
    AMAZON_FORECAST_DESCRIBE_DATASET = "AmazonForecast.DescribeDataset"

    __str__ = str.__str__


XAmzTargetDescribeDatasetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDataset | str, open_enum_validator(XAmzTargetDescribeDataset)
]
