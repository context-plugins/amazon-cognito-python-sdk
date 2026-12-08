from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Record(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for the record."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the record."""

    sync_count: Optional[int] = Field(default=UNSET, alias="SyncCount")
    """The server sync count for this record."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date on which the record was last modified."""

    last_modified_by: Optional[str] = Field(default=UNSET, alias="LastModifiedBy")
    """The user/device that made the last change to this record."""

    device_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeviceLastModifiedDate")
    """The last modified date of the client device."""


class RecordDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
    sync_count: NotRequired[int]
    last_modified_date: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[str]
    device_last_modified_date: NotRequired[RFC3339DateTime]
