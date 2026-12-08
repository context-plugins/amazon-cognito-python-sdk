from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetGroupRequest(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the group that you want to get information about."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the group that you want to query."""


class GetGroupRequestDict(TypedDict):
    group_name: str
    user_pool_id: str
