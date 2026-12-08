from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NewDeviceMetadataType(SdkBaseModel):
    device_key: Optional[str] = Field(default=UNSET, alias="DeviceKey")
    """The device key, an identifier used in generating the DEVICE_PASSWORD_VERIFIER for device SRP authentication."""

    device_group_key: Optional[str] = Field(default=UNSET, alias="DeviceGroupKey")
    """The device group key, an identifier used in generating the DEVICE_PASSWORD_VERIFIER for device SRP
    authentication."""


class NewDeviceMetadataTypeDict(TypedDict):
    device_key: NotRequired[str]
    device_group_key: NotRequired[str]
