from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_description_type import UserPoolDescriptionType, UserPoolDescriptionTypeDict


class ListUserPoolsResponse(SdkBaseModel):
    user_pools: Optional[list[UserPoolDescriptionType]] = Field(default=UNSET, alias="UserPools")
    """An array of user pools and their configuration details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListUserPoolsResponseDict(TypedDict):
    user_pools: NotRequired[list[UserPoolDescriptionTypeDict]]
    next_token: NotRequired[str]
