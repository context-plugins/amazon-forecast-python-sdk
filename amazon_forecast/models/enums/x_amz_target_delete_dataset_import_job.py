from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDatasetImportJob(str, Enum):
    AMAZON_FORECAST_DELETE_DATASET_IMPORT_JOB = "AmazonForecast.DeleteDatasetImportJob"

    __str__ = str.__str__


XAmzTargetDeleteDatasetImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDatasetImportJob | str, open_enum_validator(XAmzTargetDeleteDatasetImportJob)
]
