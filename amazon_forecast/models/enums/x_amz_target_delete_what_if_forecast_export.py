from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWhatIfForecastExport(str, Enum):
    AMAZON_FORECAST_DELETE_WHAT_IF_FORECAST_EXPORT = "AmazonForecast.DeleteWhatIfForecastExport"

    __str__ = str.__str__


XAmzTargetDeleteWhatIfForecastExportOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWhatIfForecastExport | str, open_enum_validator(XAmzTargetDeleteWhatIfForecastExport)
]
