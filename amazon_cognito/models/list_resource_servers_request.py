from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListResourceServersRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to list resource servers."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of resource servers that you want Amazon Cognito to return in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class ListResourceServersRequestDict(TypedDict):
    user_pool_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
