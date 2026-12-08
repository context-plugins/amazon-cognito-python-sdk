from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteWebAuthnCredentialRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    credential_id: str = Field(alias="CredentialId")
    """The unique identifier of the passkey that you want to delete."""


class DeleteWebAuthnCredentialRequestDict(TypedDict):
    access_token: str
    credential_id: str
