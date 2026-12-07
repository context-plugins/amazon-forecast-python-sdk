from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDatasets(str, Enum):
    AMAZON_FORECAST_LIST_DATASETS = "AmazonForecast.ListDatasets"

    __str__ = str.__str__


XAmzTargetListDatasetsOrStr: TypeAlias = Annotated[
    XAmzTargetListDatasets | str, open_enum_validator(XAmzTargetListDatasets)
]
