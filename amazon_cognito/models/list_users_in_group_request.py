from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUsersInGroupRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to view the membership of the requested group."""

    group_name: str = Field(alias="GroupName")
    """The name of the group that you want to query for user membership."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of groups that you want Amazon Cognito to return in the response. In some SDK contexts, this
    operation might return fewer items than you specify in the Limit parameter without having reached the end of the
    full list. If the response contains a PaginationToken, then there are more results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class ListUsersInGroupRequestDict(TypedDict):
    user_pool_id: str
    group_name: str
    limit: NotRequired[int]
    next_token: NotRequired[str]
