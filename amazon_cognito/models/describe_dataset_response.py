from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset import Dataset, DatasetDict


class DescribeDatasetResponse(SdkBaseModel):
    dataset: Optional[Dataset] = Field(default=UNSET, alias="Dataset")


class DescribeDatasetResponseDict(TypedDict):
    dataset: NotRequired[DatasetDict]
