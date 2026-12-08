from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceKeyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class DeviceKeyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
