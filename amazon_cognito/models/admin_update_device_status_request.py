from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_remembered_status import DeviceRememberedStatusOrStr


class AdminUpdateDeviceStatusRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to change a user's device status."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    device_key: str = Field(alias="DeviceKey")
    """The unique identifier, or device key, of the device that you want to update the status for."""

    device_remembered_status: Optional[DeviceRememberedStatusOrStr] = Field(
        default=UNSET, alias="DeviceRememberedStatus"
    )
    """To enable device authentication with the specified device, set to remembered.To disable, set to
    not_remembered."""


class AdminUpdateDeviceStatusRequestDict(TypedDict):
    user_pool_id: str
    username: str
    device_key: str
    device_remembered_status: NotRequired[DeviceRememberedStatusOrStr]
