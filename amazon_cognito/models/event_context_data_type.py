from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventContextDataType(SdkBaseModel):
    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The source IP address of your user's device."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The user's device name."""

    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """The user's time zone."""

    city: Optional[str] = Field(default=UNSET, alias="City")
    """The user's city."""

    country: Optional[str] = Field(default=UNSET, alias="Country")
    """The user's country."""


class EventContextDataTypeDict(TypedDict):
    ip_address: NotRequired[str]
    device_name: NotRequired[str]
    timezone: NotRequired[str]
    city: NotRequired[str]
    country: NotRequired[str]
