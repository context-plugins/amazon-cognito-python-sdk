from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_type import UserType, UserTypeDict


class ListUsersInGroupResponse(SdkBaseModel):
    users: Optional[list[UserType]] = Field(default=UNSET, alias="Users")
    """An array of users who are members in the group, and their attributes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListUsersInGroupResponseDict(TypedDict):
    users: NotRequired[list[UserTypeDict]]
    next_token: NotRequired[str]
