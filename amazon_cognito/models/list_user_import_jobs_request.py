from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUserImportJobsRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to list import jobs."""

    max_results: int = Field(alias="MaxResults")
    """The maximum number of import jobs that you want Amazon Cognito to return in the response."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class ListUserImportJobsRequestDict(TypedDict):
    user_pool_id: str
    max_results: int
    pagination_token: NotRequired[str]
