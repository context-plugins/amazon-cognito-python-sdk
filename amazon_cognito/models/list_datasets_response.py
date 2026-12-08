from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset import Dataset, DatasetDict


class ListDatasetsResponse(SdkBaseModel):
    datasets: Optional[list[Dataset]] = Field(default=UNSET, alias="Datasets")
    """A set of datasets."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """Number of datasets returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token for obtaining the next page of results."""


class ListDatasetsResponseDict(TypedDict):
    datasets: NotRequired[list[DatasetDict]]
    count: NotRequired[int]
    next_token: NotRequired[str]
