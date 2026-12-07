from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteExplainability(str, Enum):
    AMAZON_FORECAST_DELETE_EXPLAINABILITY = "AmazonForecast.DeleteExplainability"

    __str__ = str.__str__


XAmzTargetDeleteExplainabilityOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteExplainability | str, open_enum_validator(XAmzTargetDeleteExplainability)
]
