from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExplainabilityExport(str, Enum):
    AMAZON_FORECAST_DESCRIBE_EXPLAINABILITY_EXPORT = "AmazonForecast.DescribeExplainabilityExport"

    __str__ = str.__str__


XAmzTargetDescribeExplainabilityExportOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExplainabilityExport | str, open_enum_validator(XAmzTargetDescribeExplainabilityExport)
]
