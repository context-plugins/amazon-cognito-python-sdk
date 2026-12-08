from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListWebAuthnCredentialsRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of the user's passkey credentials that you want to return."""


class ListWebAuthnCredentialsRequestDict(TypedDict):
    access_token: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
