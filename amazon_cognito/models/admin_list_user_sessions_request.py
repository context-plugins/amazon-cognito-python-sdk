from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdminListUserSessionsRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the user."""

    username: str = Field(alias="Username")
    """The username of the user whose sessions you want to list."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token that Amazon Cognito returned in a previous response. Use this value to retrieve the next page
    of results if a NextToken was included in a prior response."""


class AdminListUserSessionsRequestDict(TypedDict):
    user_pool_id: str
    username: str
    next_token: NotRequired[str]
