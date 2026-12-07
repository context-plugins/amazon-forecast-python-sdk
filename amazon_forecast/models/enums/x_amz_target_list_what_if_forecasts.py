from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWhatIfForecasts(str, Enum):
    AMAZON_FORECAST_LIST_WHAT_IF_FORECASTS = "AmazonForecast.ListWhatIfForecasts"

    __str__ = str.__str__


XAmzTargetListWhatIfForecastsOrStr: TypeAlias = Annotated[
    XAmzTargetListWhatIfForecasts | str, open_enum_validator(XAmzTargetListWhatIfForecasts)
]
