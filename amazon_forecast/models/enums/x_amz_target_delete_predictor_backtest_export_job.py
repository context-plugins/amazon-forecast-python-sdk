from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePredictorBacktestExportJob(str, Enum):
    AMAZON_FORECAST_DELETE_PREDICTOR_BACKTEST_EXPORT_JOB = "AmazonForecast.DeletePredictorBacktestExportJob"

    __str__ = str.__str__


XAmzTargetDeletePredictorBacktestExportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePredictorBacktestExportJob | str, open_enum_validator(XAmzTargetDeletePredictorBacktestExportJob)
]
