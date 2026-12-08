from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_type import GroupType, GroupTypeDict


class GetGroupResponse(SdkBaseModel):
    group: Optional[GroupType] = Field(default=UNSET, alias="Group")


class GetGroupResponseDict(TypedDict):
    group: NotRequired[GroupTypeDict]
