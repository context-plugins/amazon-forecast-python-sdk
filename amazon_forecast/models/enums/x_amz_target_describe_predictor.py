from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePredictor(str, Enum):
    AMAZON_FORECAST_DESCRIBE_PREDICTOR = "AmazonForecast.DescribePredictor"

    __str__ = str.__str__


XAmzTargetDescribePredictorOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePredictor | str, open_enum_validator(XAmzTargetDescribePredictor)
]
