from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterDeviceResponse(SdkBaseModel):
    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The unique ID generated for this device by Cognito."""


class RegisterDeviceResponseDict(TypedDict):
    device_id: NotRequired[str]
