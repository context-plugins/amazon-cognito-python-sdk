from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.op import OpOrStr


class RecordPatch(SdkBaseModel):
    op: OpOrStr = Field(alias="Op")
    """An operation, either replace or remove."""

    key: str = Field(alias="Key")
    """The key associated with the record patch."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value associated with the record patch."""

    sync_count: int = Field(alias="SyncCount")
    """Last known server sync count for this record. Set to 0 if unknown."""

    device_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeviceLastModifiedDate")
    """The last modified date of the client device."""


class RecordPatchDict(TypedDict):
    op: OpOrStr
    key: str
    value: NotRequired[str]
    sync_count: int
    device_last_modified_date: NotRequired[RFC3339DateTime]
