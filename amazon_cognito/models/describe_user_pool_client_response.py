from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_client_type import UserPoolClientType, UserPoolClientTypeDict


class DescribeUserPoolClientResponse(SdkBaseModel):
    user_pool_client: Optional[UserPoolClientType] = Field(default=UNSET, alias="UserPoolClient")


class DescribeUserPoolClientResponseDict(TypedDict):
    user_pool_client: NotRequired[UserPoolClientTypeDict]
