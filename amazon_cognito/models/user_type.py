from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_type import AttributeType, AttributeTypeDict
from .enums.user_status import UserStatusOrStr
from .mfa_option_type import MfaOptionType, MfaOptionTypeDict


class UserType(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user's username."""

    attributes: Optional[list[AttributeType]] = Field(default=UNSET, alias="Attributes")
    """Names and values of a user's attributes, for example email."""

    user_create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UserCreateDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    user_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UserLastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether the user's account is enabled or disabled."""

    user_status: Optional[UserStatusOrStr] = Field(default=UNSET, alias="UserStatus")
    """The user status. This can be one of the following: UNCONFIRMED: User has been created but not confirmed.
    CONFIRMED: User has been confirmed. EXTERNAL_PROVIDER: User signed in with a third-party IdP. RESET_REQUIRED: User
    is confirmed, but the user must request a code and reset their password before they can sign in.
    FORCE_CHANGE_PASSWORD: The user is confirmed and the user can sign in using a temporary password, but on first
    sign-in, the user must change their password to a new value before doing anything else. The statuses ARCHIVED,
    UNKNOWN, and COMPROMISED are no longer used."""

    mfa_options: Optional[list[MfaOptionType]] = Field(default=UNSET, alias="MFAOptions")
    """The user's MFA configuration."""


class UserTypeDict(TypedDict):
    username: NotRequired[str]
    attributes: NotRequired[list[AttributeTypeDict]]
    user_create_date: NotRequired[RFC3339DateTime]
    user_last_modified_date: NotRequired[RFC3339DateTime]
    enabled: NotRequired[bool]
    user_status: NotRequired[UserStatusOrStr]
    mfa_options: NotRequired[list[MfaOptionTypeDict]]
