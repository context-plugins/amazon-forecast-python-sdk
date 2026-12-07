from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePredictor(str, Enum):
    AMAZON_FORECAST_DELETE_PREDICTOR = "AmazonForecast.DeletePredictor"

    __str__ = str.__str__


XAmzTargetDeletePredictorOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePredictor | str, open_enum_validator(XAmzTargetDeletePredictor)
]
