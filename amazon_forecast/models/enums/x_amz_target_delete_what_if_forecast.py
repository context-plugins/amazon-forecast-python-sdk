from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWhatIfForecast(str, Enum):
    AMAZON_FORECAST_DELETE_WHAT_IF_FORECAST = "AmazonForecast.DeleteWhatIfForecast"

    __str__ = str.__str__


XAmzTargetDeleteWhatIfForecastOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWhatIfForecast | str, open_enum_validator(XAmzTargetDeleteWhatIfForecast)
]
