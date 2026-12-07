from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePredictorBacktestExportJob(str, Enum):
    AMAZON_FORECAST_DESCRIBE_PREDICTOR_BACKTEST_EXPORT_JOB = "AmazonForecast.DescribePredictorBacktestExportJob"

    __str__ = str.__str__


XAmzTargetDescribePredictorBacktestExportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePredictorBacktestExportJob | str,
    open_enum_validator(XAmzTargetDescribePredictorBacktestExportJob),
]
