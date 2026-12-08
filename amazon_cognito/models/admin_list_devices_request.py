from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdminListDevicesRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where the device owner is a user."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of devices that you want Amazon Cognito to return in the response."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class AdminListDevicesRequestDict(TypedDict):
    user_pool_id: str
    username: str
    limit: NotRequired[int]
    pagination_token: NotRequired[str]
