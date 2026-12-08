from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartWebAuthnRegistrationRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""


class StartWebAuthnRegistrationRequestDict(TypedDict):
    access_token: str
