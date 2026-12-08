from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record import Record, RecordDict


class ListRecordsResponse(SdkBaseModel):
    records: Optional[list[Record]] = Field(default=UNSET, alias="Records")
    """A list of all records."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token for obtaining the next page of results."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """Total number of records."""

    dataset_sync_count: Optional[int] = Field(default=UNSET, alias="DatasetSyncCount")
    """Server sync count for this dataset."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The user/device that made the last change to this record."""

    merged_dataset_names: Optional[list[str]] = Field(default=UNSET, alias="MergedDatasetNames")
    """Names of merged datasets."""

    dataset_exists: Optional[bool] = Field(default=UNSET, alias="DatasetExists")
    """Indicates whether the dataset exists."""

    dataset_deleted_after_requested_sync_count: Optional[bool] = Field(
        default=UNSET, alias="DatasetDeletedAfterRequestedSyncCount"
    )
    """A boolean value specifying whether to delete the dataset locally."""

    sync_session_token: Optional[str] = Field(default=UNSET, alias="SyncSessionToken")
    """A token containing a session ID, identity ID, and expiration."""


class ListRecordsResponseDict(TypedDict):
    records: NotRequired[list[RecordDict]]
    next_token: NotRequired[str]
    count: NotRequired[int]
    dataset_sync_count: NotRequired[int]
    last_modified_by: NotRequired[str]
    merged_dataset_names: NotRequired[list[str]]
    dataset_exists: NotRequired[bool]
    dataset_deleted_after_requested_sync_count: NotRequired[bool]
    sync_session_token: NotRequired[str]
