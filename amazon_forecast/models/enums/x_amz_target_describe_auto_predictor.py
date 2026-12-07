from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAutoPredictor(str, Enum):
    AMAZON_FORECAST_DESCRIBE_AUTO_PREDICTOR = "AmazonForecast.DescribeAutoPredictor"

    __str__ = str.__str__


XAmzTargetDescribeAutoPredictorOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAutoPredictor | str, open_enum_validator(XAmzTargetDescribeAutoPredictor)
]
