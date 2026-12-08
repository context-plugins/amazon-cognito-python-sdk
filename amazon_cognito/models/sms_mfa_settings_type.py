from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SmsMfaSettingsType(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether SMS message MFA is activated. If an MFA type is activated for a user, the user will be prompted
    for MFA during all sign-in attempts, unless device tracking is turned on and the device has been trusted."""

    preferred_mfa: Optional[bool] = Field(default=UNSET, alias="PreferredMfa")
    """Specifies whether SMS is the preferred MFA method. If true, your user pool prompts the specified user for a code
    delivered by SMS message after username-password sign-in succeeds."""


class SmsMfaSettingsTypeDict(TypedDict):
    enabled: NotRequired[bool]
    preferred_mfa: NotRequired[bool]
