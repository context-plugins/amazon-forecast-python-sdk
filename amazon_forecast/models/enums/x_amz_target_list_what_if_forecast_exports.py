from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWhatIfForecastExports(str, Enum):
    AMAZON_FORECAST_LIST_WHAT_IF_FORECAST_EXPORTS = "AmazonForecast.ListWhatIfForecastExports"

    __str__ = str.__str__


XAmzTargetListWhatIfForecastExportsOrStr: TypeAlias = Annotated[
    XAmzTargetListWhatIfForecastExports | str, open_enum_validator(XAmzTargetListWhatIfForecastExports)
]
