from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartWebAuthnRegistrationResponse(SdkBaseModel):
    credential_creation_options: dict[str, Any] = Field(alias="CredentialCreationOptions")
    """The information that a user can provide in their request to register with their passkey provider."""


class StartWebAuthnRegistrationResponseDict(TypedDict):
    credential_creation_options: dict[str, Any]
