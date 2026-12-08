from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebAuthnMfaSettingsType(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether passkey MFA is activated for a user. When activated, the user's passkey authentication requires
    user verification, and passkey sign-in is available when MFA is required. The user must also have at least one other
    MFA method such as SMS, TOTP, or email activated to prevent account lockout."""


class WebAuthnMfaSettingsTypeDict(TypedDict):
    enabled: NotRequired[bool]
