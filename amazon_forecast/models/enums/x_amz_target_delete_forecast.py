from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteForecast(str, Enum):
    AMAZON_FORECAST_DELETE_FORECAST = "AmazonForecast.DeleteForecast"

    __str__ = str.__str__


XAmzTargetDeleteForecastOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteForecast | str, open_enum_validator(XAmzTargetDeleteForecast)
]
