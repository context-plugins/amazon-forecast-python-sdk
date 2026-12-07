from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDatasetGroups(str, Enum):
    AMAZON_FORECAST_LIST_DATASET_GROUPS = "AmazonForecast.ListDatasetGroups"

    __str__ = str.__str__


XAmzTargetListDatasetGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListDatasetGroups | str, open_enum_validator(XAmzTargetListDatasetGroups)
]
