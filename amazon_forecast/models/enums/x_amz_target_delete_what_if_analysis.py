from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWhatIfAnalysis(str, Enum):
    AMAZON_FORECAST_DELETE_WHAT_IF_ANALYSIS = "AmazonForecast.DeleteWhatIfAnalysis"

    __str__ = str.__str__


XAmzTargetDeleteWhatIfAnalysisOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWhatIfAnalysis | str, open_enum_validator(XAmzTargetDeleteWhatIfAnalysis)
]
