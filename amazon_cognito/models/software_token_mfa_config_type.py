from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SoftwareTokenMfaConfigType(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """The activation state of TOTP MFA."""


class SoftwareTokenMfaConfigTypeDict(TypedDict):
    enabled: NotRequired[bool]
