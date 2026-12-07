from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPredictors(str, Enum):
    AMAZON_FORECAST_LIST_PREDICTORS = "AmazonForecast.ListPredictors"

    __str__ = str.__str__


XAmzTargetListPredictorsOrStr: TypeAlias = Annotated[
    XAmzTargetListPredictors | str, open_enum_validator(XAmzTargetListPredictors)
]
