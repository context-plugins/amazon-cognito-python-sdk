from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGroupRequest(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the group that you want to delete."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete the group."""


class DeleteGroupRequestDict(TypedDict):
    group_name: str
    user_pool_id: str
