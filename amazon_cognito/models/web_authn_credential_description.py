from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WebAuthnCredentialDescription(SdkBaseModel):
    credential_id: str = Field(alias="CredentialId")
    """The unique identifier of the passkey credential."""

    friendly_credential_name: str = Field(alias="FriendlyCredentialName")
    """An automatically-generated friendly name for the passkey credential."""

    relying_party_id: str = Field(alias="RelyingPartyId")
    """The relying-party ID of the provider for the passkey credential."""

    authenticator_attachment: Optional[str] = Field(default=UNSET, alias="AuthenticatorAttachment")
    """The general category of the passkey authenticator. Can be a platform, or on-device authenticator like a built-in
    fingerprint scanner, or a cross-platform device that's not attached to the device like a Bluetooth security key."""

    authenticator_transports: list[str] = Field(alias="AuthenticatorTransports")
    """Information about the transport methods of the passkey credential, for example USB or Bluetooth Low Energy."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class WebAuthnCredentialDescriptionDict(TypedDict):
    credential_id: str
    friendly_credential_name: str
    relying_party_id: str
    authenticator_attachment: NotRequired[str]
    authenticator_transports: list[str]
    created_at: RFC3339DateTime
