from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_type import GroupType, GroupTypeDict


class CreateGroupResponse(SdkBaseModel):
    group: Optional[GroupType] = Field(default=UNSET, alias="Group")


class CreateGroupResponseDict(TypedDict):
    group: NotRequired[GroupTypeDict]
