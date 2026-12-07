from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListForecastExportJobs(str, Enum):
    AMAZON_FORECAST_LIST_FORECAST_EXPORT_JOBS = "AmazonForecast.ListForecastExportJobs"

    __str__ = str.__str__


XAmzTargetListForecastExportJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListForecastExportJobs | str, open_enum_validator(XAmzTargetListForecastExportJobs)
]
