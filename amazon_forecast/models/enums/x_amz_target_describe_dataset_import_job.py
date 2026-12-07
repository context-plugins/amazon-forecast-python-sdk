from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDatasetImportJob(str, Enum):
    AMAZON_FORECAST_DESCRIBE_DATASET_IMPORT_JOB = "AmazonForecast.DescribeDatasetImportJob"

    __str__ = str.__str__


XAmzTargetDescribeDatasetImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDatasetImportJob | str, open_enum_validator(XAmzTargetDescribeDatasetImportJob)
]
