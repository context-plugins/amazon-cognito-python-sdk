from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .web_authn_credential_description import WebAuthnCredentialDescription, WebAuthnCredentialDescriptionDict


class ListWebAuthnCredentialsResponse(SdkBaseModel):
    credentials: list[WebAuthnCredentialDescription] = Field(alias="Credentials")
    """A list of registered passkeys for a user."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class ListWebAuthnCredentialsResponseDict(TypedDict):
    credentials: list[WebAuthnCredentialDescriptionDict]
    next_token: NotRequired[str]
