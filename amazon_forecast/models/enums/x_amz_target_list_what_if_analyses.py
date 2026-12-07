from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWhatIfAnalyses(str, Enum):
    AMAZON_FORECAST_LIST_WHAT_IF_ANALYSES = "AmazonForecast.ListWhatIfAnalyses"

    __str__ = str.__str__


XAmzTargetListWhatIfAnalysesOrStr: TypeAlias = Annotated[
    XAmzTargetListWhatIfAnalyses | str, open_enum_validator(XAmzTargetListWhatIfAnalyses)
]
