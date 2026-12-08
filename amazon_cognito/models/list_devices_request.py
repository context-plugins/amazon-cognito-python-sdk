from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDevicesRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of devices that you want Amazon Cognito to return in the response."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class ListDevicesRequestDict(TypedDict):
    access_token: str
    limit: NotRequired[int]
    pagination_token: NotRequired[str]
