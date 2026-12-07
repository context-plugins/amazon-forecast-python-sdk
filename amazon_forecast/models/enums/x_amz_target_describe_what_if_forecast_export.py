from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeWhatIfForecastExport(str, Enum):
    AMAZON_FORECAST_DESCRIBE_WHAT_IF_FORECAST_EXPORT = "AmazonForecast.DescribeWhatIfForecastExport"

    __str__ = str.__str__


XAmzTargetDescribeWhatIfForecastExportOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeWhatIfForecastExport | str, open_enum_validator(XAmzTargetDescribeWhatIfForecastExport)
]
