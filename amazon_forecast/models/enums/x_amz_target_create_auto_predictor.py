from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateAutoPredictor(str, Enum):
    AMAZON_FORECAST_CREATE_AUTO_PREDICTOR = "AmazonForecast.CreateAutoPredictor"

    __str__ = str.__str__


XAmzTargetCreateAutoPredictorOrStr: TypeAlias = Annotated[
    XAmzTargetCreateAutoPredictor | str, open_enum_validator(XAmzTargetCreateAutoPredictor)
]
