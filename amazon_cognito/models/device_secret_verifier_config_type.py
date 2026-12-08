from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceSecretVerifierConfigType(SdkBaseModel):
    password_verifier: Optional[str] = Field(default=UNSET, alias="PasswordVerifier")
    """A password verifier for a user's device. Used in SRP authentication."""

    salt: Optional[str] = Field(default=UNSET, alias="Salt")
    """The salt that you want to use in SRP authentication with the user's device."""


class DeviceSecretVerifierConfigTypeDict(TypedDict):
    password_verifier: NotRequired[str]
    salt: NotRequired[str]
