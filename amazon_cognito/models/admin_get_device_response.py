from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .device_type import DeviceType, DeviceTypeDict


class AdminGetDeviceResponse(SdkBaseModel):
    device: DeviceType = Field(alias="Device")


class AdminGetDeviceResponseDict(TypedDict):
    device: DeviceTypeDict
