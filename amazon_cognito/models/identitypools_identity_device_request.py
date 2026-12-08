from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.platform import PlatformOrStr


class IdentitypoolsIdentityDeviceRequest(SdkBaseModel):
    platform: PlatformOrStr = Field(alias="Platform")
    """The SNS platform type (e.g. GCM, SDM, APNS, APNS_SANDBOX)."""

    token: str = Field(alias="Token")
    """The push token."""


class IdentitypoolsIdentityDeviceRequestDict(TypedDict):
    platform: PlatformOrStr
    token: str
