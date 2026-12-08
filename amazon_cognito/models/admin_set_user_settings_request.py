from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .mfa_option_type import MfaOptionType, MfaOptionTypeDict


class AdminSetUserSettingsRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the user whose options you're setting."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    mfa_options: list[MfaOptionType] = Field(alias="MFAOptions")
    """You can use this parameter only to set an SMS configuration that uses SMS for delivery."""


class AdminSetUserSettingsRequestDict(TypedDict):
    user_pool_id: str
    username: str
    mfa_options: list[MfaOptionTypeDict]
