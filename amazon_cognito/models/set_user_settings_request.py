from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .mfa_option_type import MfaOptionType, MfaOptionTypeDict


class SetUserSettingsRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    mfa_options: list[MfaOptionType] = Field(alias="MFAOptions")
    """You can use this parameter only to set an SMS configuration that uses SMS for delivery."""


class SetUserSettingsRequestDict(TypedDict):
    access_token: str
    mfa_options: list[MfaOptionTypeDict]
