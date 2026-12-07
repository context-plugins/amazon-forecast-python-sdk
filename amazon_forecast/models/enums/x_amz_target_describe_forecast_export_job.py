from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeForecastExportJob(str, Enum):
    AMAZON_FORECAST_DESCRIBE_FORECAST_EXPORT_JOB = "AmazonForecast.DescribeForecastExportJob"

    __str__ = str.__str__


XAmzTargetDescribeForecastExportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeForecastExportJob | str, open_enum_validator(XAmzTargetDescribeForecastExportJob)
]
