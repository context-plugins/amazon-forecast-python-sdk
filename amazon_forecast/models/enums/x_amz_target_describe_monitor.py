from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMonitor(str, Enum):
    AMAZON_FORECAST_DESCRIBE_MONITOR = "AmazonForecast.DescribeMonitor"

    __str__ = str.__str__


XAmzTargetDescribeMonitorOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMonitor | str, open_enum_validator(XAmzTargetDescribeMonitor)
]
