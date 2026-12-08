from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateSoftwareTokenRequest(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin. You can provide either an access token or a session ID in the request."""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session identifier that maintains the state of authentication requests and challenge responses. In
    AssociateSoftwareToken, this is the session ID from a successful sign-in. You can provide either an access token or
    a session ID in the request."""


class AssociateSoftwareTokenRequestDict(TypedDict):
    access_token: NotRequired[str]
    session: NotRequired[str]
