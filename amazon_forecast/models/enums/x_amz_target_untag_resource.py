from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagResource(str, Enum):
    AMAZON_FORECAST_UNTAG_RESOURCE = "AmazonForecast.UntagResource"

    __str__ = str.__str__


XAmzTargetUntagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetUntagResource | str, open_enum_validator(XAmzTargetUntagResource)
]
