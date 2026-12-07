from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeWhatIfForecast(str, Enum):
    AMAZON_FORECAST_DESCRIBE_WHAT_IF_FORECAST = "AmazonForecast.DescribeWhatIfForecast"

    __str__ = str.__str__


XAmzTargetDescribeWhatIfForecastOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeWhatIfForecast | str, open_enum_validator(XAmzTargetDescribeWhatIfForecast)
]
