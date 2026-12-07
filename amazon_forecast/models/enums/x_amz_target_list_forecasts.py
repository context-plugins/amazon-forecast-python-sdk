from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListForecasts(str, Enum):
    AMAZON_FORECAST_LIST_FORECASTS = "AmazonForecast.ListForecasts"

    __str__ = str.__str__


XAmzTargetListForecastsOrStr: TypeAlias = Annotated[
    XAmzTargetListForecasts | str, open_enum_validator(XAmzTargetListForecasts)
]
