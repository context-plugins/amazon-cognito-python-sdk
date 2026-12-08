from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_type import UserPoolType, UserPoolTypeDict


class DescribeUserPoolResponse(SdkBaseModel):
    user_pool: Optional[UserPoolType] = Field(default=UNSET, alias="UserPool")


class DescribeUserPoolResponseDict(TypedDict):
    user_pool: NotRequired[UserPoolTypeDict]
