from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeWhatIfAnalysis(str, Enum):
    AMAZON_FORECAST_DESCRIBE_WHAT_IF_ANALYSIS = "AmazonForecast.DescribeWhatIfAnalysis"

    __str__ = str.__str__


XAmzTargetDescribeWhatIfAnalysisOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeWhatIfAnalysis | str, open_enum_validator(XAmzTargetDescribeWhatIfAnalysis)
]
