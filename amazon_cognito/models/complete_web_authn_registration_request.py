from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CompleteWebAuthnRegistrationRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    credential: dict[str, Any] = Field(alias="Credential")
    """A RegistrationResponseJSON public-key credential response from the user's passkey provider."""


class CompleteWebAuthnRegistrationRequestDict(TypedDict):
    access_token: str
    credential: dict[str, Any]
