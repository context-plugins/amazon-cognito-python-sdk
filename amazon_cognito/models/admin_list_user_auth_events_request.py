from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdminListUserAuthEventsRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The Id of the user pool that contains the user profile with the logged events."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of authentication events to return. Returns 60 events if you set MaxResults to 0, or if you
    don't include a MaxResults parameter."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class AdminListUserAuthEventsRequestDict(TypedDict):
    user_pool_id: str
    username: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
