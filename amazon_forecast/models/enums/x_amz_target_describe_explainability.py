from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExplainability(str, Enum):
    AMAZON_FORECAST_DESCRIBE_EXPLAINABILITY = "AmazonForecast.DescribeExplainability"

    __str__ = str.__str__


XAmzTargetDescribeExplainabilityOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExplainability | str, open_enum_validator(XAmzTargetDescribeExplainability)
]
