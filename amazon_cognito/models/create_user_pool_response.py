from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_type import UserPoolType, UserPoolTypeDict


class CreateUserPoolResponse(SdkBaseModel):
    user_pool: Optional[UserPoolType] = Field(default=UNSET, alias="UserPool")


class CreateUserPoolResponseDict(TypedDict):
    user_pool: NotRequired[UserPoolTypeDict]
