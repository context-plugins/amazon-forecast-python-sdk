from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeForecast(str, Enum):
    AMAZON_FORECAST_DESCRIBE_FORECAST = "AmazonForecast.DescribeForecast"

    __str__ = str.__str__


XAmzTargetDescribeForecastOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeForecast | str, open_enum_validator(XAmzTargetDescribeForecast)
]
