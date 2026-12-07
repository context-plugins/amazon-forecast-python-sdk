from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteExplainabilityExport(str, Enum):
    AMAZON_FORECAST_DELETE_EXPLAINABILITY_EXPORT = "AmazonForecast.DeleteExplainabilityExport"

    __str__ = str.__str__


XAmzTargetDeleteExplainabilityExportOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteExplainabilityExport | str, open_enum_validator(XAmzTargetDeleteExplainabilityExport)
]
