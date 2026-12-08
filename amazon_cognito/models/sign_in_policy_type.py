from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_first_auth_factor import AllowedFirstAuthFactorOrStr


class SignInPolicyType(SdkBaseModel):
    allowed_first_auth_factors: Optional[list[AllowedFirstAuthFactorOrStr]] = Field(
        default=UNSET, alias="AllowedFirstAuthFactors"
    )
    """The sign-in methods that a user pool supports as the first factor. You can permit users to start authentication
    with a standard username and password, or with other one-time password and hardware factors. SOFTWARE_TOKEN is not
    currently supported as a first auth factor. Do not include this value in AllowedFirstAuthFactors."""


class SignInPolicyTypeDict(TypedDict):
    allowed_first_auth_factors: NotRequired[list[AllowedFirstAuthFactorOrStr]]
