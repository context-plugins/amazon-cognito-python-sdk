from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_type import UserType, UserTypeDict


class ListUsersResponse(SdkBaseModel):
    users: Optional[list[UserType]] = Field(default=UNSET, alias="Users")
    """An array of user pool users who match your query, and their attributes. Between different requests, you might
    observe variations in the sequence that users in this response object are sorted into. The sort order of users isn't
    guaranteed to follow a single pattern, but the paginated list from a single chain of requests won't return
    duplicates."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListUsersResponseDict(TypedDict):
    users: NotRequired[list[UserTypeDict]]
    pagination_token: NotRequired[str]
