from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListMonitorEvaluations(str, Enum):
    AMAZON_FORECAST_LIST_MONITOR_EVALUATIONS = "AmazonForecast.ListMonitorEvaluations"

    __str__ = str.__str__


XAmzTargetListMonitorEvaluationsOrStr: TypeAlias = Annotated[
    XAmzTargetListMonitorEvaluations | str, open_enum_validator(XAmzTargetListMonitorEvaluations)
]
