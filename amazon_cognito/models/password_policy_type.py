from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PasswordPolicyType(SdkBaseModel):
    minimum_length: Optional[int] = Field(default=UNSET, alias="MinimumLength")
    """The minimum length of the password in the policy that you have set. This value can't be less than 6."""

    require_uppercase: Optional[bool] = Field(default=UNSET, alias="RequireUppercase")
    """The requirement in a password policy that users must include at least one uppercase letter in their password."""

    require_lowercase: Optional[bool] = Field(default=UNSET, alias="RequireLowercase")
    """The requirement in a password policy that users must include at least one lowercase letter in their password."""

    require_numbers: Optional[bool] = Field(default=UNSET, alias="RequireNumbers")
    """The requirement in a password policy that users must include at least one number in their password."""

    require_symbols: Optional[bool] = Field(default=UNSET, alias="RequireSymbols")
    """The requirement in a password policy that users must include at least one symbol in their password."""

    password_history_size: Optional[int] = Field(default=UNSET, alias="PasswordHistorySize")
    """The number of previous passwords that you want Amazon Cognito to restrict each user from reusing. Users can't set
    a password that matches any of n previous passwords, where n is the value of PasswordHistorySize."""

    temporary_password_validity_days: Optional[int] = Field(default=UNSET, alias="TemporaryPasswordValidityDays")
    """The number of days a temporary password is valid in the password policy. If the user doesn't sign in during this
    time, an administrator must reset their password. Defaults to 7. If you submit a value of 0, Amazon Cognito treats
    it as a null value and sets TemporaryPasswordValidityDays to its default value. When you set
    TemporaryPasswordValidityDays for a user pool, you can no longer set a value for the legacy
    UnusedAccountValidityDays parameter in that user pool."""


class PasswordPolicyTypeDict(TypedDict):
    minimum_length: NotRequired[int]
    require_uppercase: NotRequired[bool]
    require_lowercase: NotRequired[bool]
    require_numbers: NotRequired[bool]
    require_symbols: NotRequired[bool]
    password_history_size: NotRequired[int]
    temporary_password_validity_days: NotRequired[int]
