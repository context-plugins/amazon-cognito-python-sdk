from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceKeyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DeviceKeyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
