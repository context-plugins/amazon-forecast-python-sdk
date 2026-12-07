from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListMonitors(str, Enum):
    AMAZON_FORECAST_LIST_MONITORS = "AmazonForecast.ListMonitors"

    __str__ = str.__str__


XAmzTargetListMonitorsOrStr: TypeAlias = Annotated[
    XAmzTargetListMonitors | str, open_enum_validator(XAmzTargetListMonitors)
]
