from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceConfigurationType(SdkBaseModel):
    challenge_required_on_new_device: Optional[bool] = Field(default=UNSET, alias="ChallengeRequiredOnNewDevice")
    """When true, a remembered device can sign in with device authentication instead of SMS and time-based one-time
    password (TOTP) factors for multi-factor authentication (MFA). Whether or not ChallengeRequiredOnNewDevice is true,
    users who sign in with devices that have not been confirmed or remembered must still provide a second factor in a
    user pool that requires MFA."""

    device_only_remembered_on_user_prompt: Optional[bool] = Field(
        default=UNSET, alias="DeviceOnlyRememberedOnUserPrompt"
    )
    """When true, Amazon Cognito doesn't automatically remember a user's device when your app sends a ConfirmDevice API
    request. In your app, create a prompt for your user to choose whether they want to remember their device. Return the
    user's choice in an UpdateDeviceStatus API request. When DeviceOnlyRememberedOnUserPrompt is false, Amazon Cognito
    immediately remembers devices that you register in a ConfirmDevice API request."""


class DeviceConfigurationTypeDict(TypedDict):
    challenge_required_on_new_device: NotRequired[bool]
    device_only_remembered_on_user_prompt: NotRequired[bool]
