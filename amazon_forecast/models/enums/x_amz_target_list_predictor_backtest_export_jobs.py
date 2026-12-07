from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPredictorBacktestExportJobs(str, Enum):
    AMAZON_FORECAST_LIST_PREDICTOR_BACKTEST_EXPORT_JOBS = "AmazonForecast.ListPredictorBacktestExportJobs"

    __str__ = str.__str__


XAmzTargetListPredictorBacktestExportJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListPredictorBacktestExportJobs | str, open_enum_validator(XAmzTargetListPredictorBacktestExportJobs)
]
