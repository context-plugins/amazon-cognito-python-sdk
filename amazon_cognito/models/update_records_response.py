from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record import Record, RecordDict


class UpdateRecordsResponse(SdkBaseModel):
    records: Optional[list[Record]] = Field(default=UNSET, alias="Records")
    """A list of records that have been updated."""


class UpdateRecordsResponseDict(TypedDict):
    records: NotRequired[list[RecordDict]]
