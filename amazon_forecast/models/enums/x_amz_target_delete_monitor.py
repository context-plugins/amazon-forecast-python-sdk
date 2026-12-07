from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteMonitor(str, Enum):
    AMAZON_FORECAST_DELETE_MONITOR = "AmazonForecast.DeleteMonitor"

    __str__ = str.__str__


XAmzTargetDeleteMonitorOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteMonitor | str, open_enum_validator(XAmzTargetDeleteMonitor)
]
