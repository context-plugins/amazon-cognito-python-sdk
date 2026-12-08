from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUserSessionsRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the user whose sessions you want to list. Amazon Cognito
    derives the user pool and username from this token."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token that Amazon Cognito returned in a previous response. Use this value to retrieve the next page
    of results if a NextToken was included in a prior response."""


class ListUserSessionsRequestDict(TypedDict):
    access_token: str
    next_token: NotRequired[str]
