from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .device_type import DeviceType, DeviceTypeDict


class GetDeviceResponse(SdkBaseModel):
    device: DeviceType = Field(alias="Device")


class GetDeviceResponseDict(TypedDict):
    device: DeviceTypeDict
