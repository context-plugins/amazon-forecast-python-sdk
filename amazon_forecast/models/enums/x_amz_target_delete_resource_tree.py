from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourceTree(str, Enum):
    AMAZON_FORECAST_DELETE_RESOURCE_TREE = "AmazonForecast.DeleteResourceTree"

    __str__ = str.__str__


XAmzTargetDeleteResourceTreeOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourceTree | str, open_enum_validator(XAmzTargetDeleteResourceTree)
]
