from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.factor_configuration import FactorConfigurationOrStr
from .enums.user_verification import UserVerificationOrStr


class WebAuthnConfigurationType(SdkBaseModel):
    relying_party_id: Optional[str] = Field(default=UNSET, alias="RelyingPartyId")
    """Sets or displays the authentication domain, typically your user pool domain, that passkey providers must use as a
    relying party (RP) in their configuration. Under the following conditions, the passkey relying party ID must be the
    fully-qualified domain name of your custom domain: The user pool is configured for passkey authentication. The user
    pool has a custom domain, whether or not it also has a prefix domain. Your application performs authentication with
    managed login or the classic hosted UI."""

    user_verification: Optional[UserVerificationOrStr] = Field(default=UNSET, alias="UserVerification")
    """When required, users can only register and sign in users with passkeys that are capable of user verification.
    When preferred, your user pool doesn't require the use of authenticators with user verification but encourages
    it."""

    factor_configuration: Optional[FactorConfigurationOrStr] = Field(default=UNSET, alias="FactorConfiguration")
    """Sets whether passkeys can be used as multi-factor authentication (MFA). When set to
    MULTI_FACTOR_WITH_USER_VERIFICATION, passkey authentication with user verification satisfies MFA requirements. When
    set to SINGLE_FACTOR or not set, passkeys are a single authentication factor. To activate this setting, your user
    pool must be in the Essentials tier or higher."""


class WebAuthnConfigurationTypeDict(TypedDict):
    relying_party_id: NotRequired[str]
    user_verification: NotRequired[UserVerificationOrStr]
    factor_configuration: NotRequired[FactorConfigurationOrStr]
