from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCsvHeaderResponse(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the requested user pool."""

    csv_header: Optional[list[str]] = Field(default=UNSET, alias="CSVHeader")
    """A comma-separated list of attributes from your user pool. Save this output to a .csv file and populate it with
    the attributes of the users that you want to import."""


class GetCsvHeaderResponseDict(TypedDict):
    user_pool_id: NotRequired[str]
    csv_header: NotRequired[list[str]]
