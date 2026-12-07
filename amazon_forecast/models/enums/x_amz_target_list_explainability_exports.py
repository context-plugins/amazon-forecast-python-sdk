from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExplainabilityExports(str, Enum):
    AMAZON_FORECAST_LIST_EXPLAINABILITY_EXPORTS = "AmazonForecast.ListExplainabilityExports"

    __str__ = str.__str__


XAmzTargetListExplainabilityExportsOrStr: TypeAlias = Annotated[
    XAmzTargetListExplainabilityExports | str, open_enum_validator(XAmzTargetListExplainabilityExports)
]
