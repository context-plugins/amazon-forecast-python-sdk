from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.condition_filter import ConditionFilterOrStr


class FilterAmazonForecastServiceWhatIfForecastApi(SdkBaseModel):
    key: str = Field(alias="Key")
    """The name of the parameter to filter on."""

    value: str = Field(alias="Value")
    """The value to match."""

    condition: ConditionFilterOrStr = Field(alias="Condition")
    """The condition to apply. To include the objects that match the statement, specify IS. To exclude matching objects,
    specify IS_NOT."""


class FilterAmazonForecastServiceWhatIfForecastApiDict(TypedDict):
    key: str
    value: str
    condition: ConditionFilterOrStr
