from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDatasetImportJobs(str, Enum):
    AMAZON_FORECAST_LIST_DATASET_IMPORT_JOBS = "AmazonForecast.ListDatasetImportJobs"

    __str__ = str.__str__


XAmzTargetListDatasetImportJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListDatasetImportJobs | str, open_enum_validator(XAmzTargetListDatasetImportJobs)
]
