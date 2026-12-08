from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCsvHeaderRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that you want to import users into."""


class GetCsvHeaderRequestDict(TypedDict):
    user_pool_id: str
