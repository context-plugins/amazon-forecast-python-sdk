from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccuracyMetrics(str, Enum):
    AMAZON_FORECAST_GET_ACCURACY_METRICS = "AmazonForecast.GetAccuracyMetrics"

    __str__ = str.__str__


XAmzTargetGetAccuracyMetricsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccuracyMetrics | str, open_enum_validator(XAmzTargetGetAccuracyMetrics)
]
