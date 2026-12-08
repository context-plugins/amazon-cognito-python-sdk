from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_remembered_status import DeviceRememberedStatusOrStr


class UpdateDeviceStatusRequest(SdkBaseModel):
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    device_key: str = Field(alias="DeviceKey")
    """The device key of the device you want to update, for example us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111."""

    device_remembered_status: Optional[DeviceRememberedStatusOrStr] = Field(
        default=UNSET, alias="DeviceRememberedStatus"
    )
    """To enable device authentication with the specified device, set to remembered.To disable, set to
    not_remembered."""


class UpdateDeviceStatusRequestDict(TypedDict):
    access_token: str
    device_key: str
    device_remembered_status: NotRequired[DeviceRememberedStatusOrStr]
