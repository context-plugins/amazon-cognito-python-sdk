from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdminGetDeviceRequest(SdkBaseModel):
    device_key: str = Field(alias="DeviceKey")
    """The key of the device that you want to delete."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where the device owner is a user."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""


class AdminGetDeviceRequestDict(TypedDict):
    device_key: str
    user_pool_id: str
    username: str
