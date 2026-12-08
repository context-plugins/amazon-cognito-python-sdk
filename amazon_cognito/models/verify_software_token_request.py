from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifySoftwareTokenRequest(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session ID from an AssociateSoftwareToken request."""

    user_code: str = Field(alias="UserCode")
    """A TOTP that the user generated in their configured authenticator app."""

    friendly_device_name: Optional[str] = Field(default=UNSET, alias="FriendlyDeviceName")
    """A friendly name for the device that's running the TOTP authenticator."""


class VerifySoftwareTokenRequestDict(TypedDict):
    access_token: NotRequired[str]
    session: NotRequired[str]
    user_code: str
    friendly_device_name: NotRequired[str]
