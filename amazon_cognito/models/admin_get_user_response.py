from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_type import AttributeType, AttributeTypeDict
from .enums.user_status_admin_get_user_response import UserStatusAdminGetUserResponseOrStr
from .mfa_option_type import MfaOptionType, MfaOptionTypeDict


class AdminGetUserResponse(SdkBaseModel):
    username: str = Field(alias="Username")
    """The username of the user that you requested."""

    user_attributes: Optional[list[AttributeType]] = Field(default=UNSET, alias="UserAttributes")
    """An array of name-value pairs of user attributes and their values, for example "email": "testuser@example.com"."""

    user_create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UserCreateDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    user_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UserLastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether the user is activated for sign-in."""

    user_status: Optional[UserStatusAdminGetUserResponseOrStr] = Field(default=UNSET, alias="UserStatus")
    """The user's status. Can be one of the following: UNCONFIRMED - User has been created but not confirmed. CONFIRMED
    - User has been confirmed. UNKNOWN - User status isn't known. RESET_REQUIRED - User is confirmed, but the user must
    request a code and reset their password before they can sign in. FORCE_CHANGE_PASSWORD - The user is confirmed and
    the user can sign in using a temporary password, but on first sign-in, the user must change their password to a new
    value before doing anything else. EXTERNAL_PROVIDER - The user signed in with a third-party identity provider."""

    mfa_options: Optional[list[MfaOptionType]] = Field(default=UNSET, alias="MFAOptions")
    """This response parameter is no longer supported. It provides information only about SMS MFA configurations. It
    doesn't provide information about time-based one-time password (TOTP) software token MFA configurations. To look up
    information about either type of MFA configuration, use UserMFASettingList instead."""

    preferred_mfa_setting: Optional[str] = Field(default=UNSET, alias="PreferredMfaSetting")
    """The user's preferred MFA. Users can prefer SMS message, email message, or TOTP MFA."""

    user_mfa_setting_list: Optional[list[str]] = Field(default=UNSET, alias="UserMFASettingList")
    """The MFA options that are activated for the user. The possible values in this list are SMS_MFA, EMAIL_OTP, and
    SOFTWARE_TOKEN_MFA."""


class AdminGetUserResponseDict(TypedDict):
    username: str
    user_attributes: NotRequired[list[AttributeTypeDict]]
    user_create_date: NotRequired[RFC3339DateTime]
    user_last_modified_date: NotRequired[RFC3339DateTime]
    enabled: NotRequired[bool]
    user_status: NotRequired[UserStatusAdminGetUserResponseOrStr]
    mfa_options: NotRequired[list[MfaOptionTypeDict]]
    preferred_mfa_setting: NotRequired[str]
    user_mfa_setting_list: NotRequired[list[str]]
