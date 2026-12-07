from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteForecastExportJob(str, Enum):
    AMAZON_FORECAST_DELETE_FORECAST_EXPORT_JOB = "AmazonForecast.DeleteForecastExportJob"

    __str__ = str.__str__


XAmzTargetDeleteForecastExportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteForecastExportJob | str, open_enum_validator(XAmzTargetDeleteForecastExportJob)
]
