from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_type import DeviceType, DeviceTypeDict


class AdminListDevicesResponse(SdkBaseModel):
    devices: Optional[list[DeviceType]] = Field(default=UNSET, alias="Devices")
    """An array of devices and their information. Each entry that's returned includes device information, last-accessed
    and created dates, and the device key."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class AdminListDevicesResponseDict(TypedDict):
    devices: NotRequired[list[DeviceTypeDict]]
    pagination_token: NotRequired[str]
