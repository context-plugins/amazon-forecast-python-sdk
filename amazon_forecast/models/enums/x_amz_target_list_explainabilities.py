from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExplainabilities(str, Enum):
    AMAZON_FORECAST_LIST_EXPLAINABILITIES = "AmazonForecast.ListExplainabilities"

    __str__ = str.__str__


XAmzTargetListExplainabilitiesOrStr: TypeAlias = Annotated[
    XAmzTargetListExplainabilities | str, open_enum_validator(XAmzTargetListExplainabilities)
]
