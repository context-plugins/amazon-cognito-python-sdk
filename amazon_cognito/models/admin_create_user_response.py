from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_type import UserType, UserTypeDict


class AdminCreateUserResponse(SdkBaseModel):
    user: Optional[UserType] = Field(default=UNSET, alias="User")


class AdminCreateUserResponseDict(TypedDict):
    user: NotRequired[UserTypeDict]
