from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_secret_verifier_config_type import DeviceSecretVerifierConfigType, DeviceSecretVerifierConfigTypeDict


class ConfirmDeviceRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    device_key: str = Field(alias="DeviceKey")
    """The unique identifier, or device key, of the device that you want to update the status for."""

    device_secret_verifier_config: Optional[DeviceSecretVerifierConfigType] = Field(
        default=UNSET, alias="DeviceSecretVerifierConfig"
    )
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """A friendly name for the device, for example MyMobilePhone."""


class ConfirmDeviceRequestDict(TypedDict):
    access_token: str
    device_key: str
    device_secret_verifier_config: NotRequired[DeviceSecretVerifierConfigTypeDict]
    device_name: NotRequired[str]
