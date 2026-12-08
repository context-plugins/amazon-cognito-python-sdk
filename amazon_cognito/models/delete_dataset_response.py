from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset import Dataset, DatasetDict


class DeleteDatasetResponse(SdkBaseModel):
    dataset: Optional[Dataset] = Field(default=UNSET, alias="Dataset")


class DeleteDatasetResponseDict(TypedDict):
    dataset: NotRequired[DatasetDict]
