from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUserPoolClientSecretsRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client whose secrets you want to list."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""


class ListUserPoolClientSecretsRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    next_token: NotRequired[str]
