from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.custom_auth_mode import CustomAuthModeOrStr


class AdvancedSecurityAdditionalFlowsType(SdkBaseModel):
    custom_auth_mode: Optional[CustomAuthModeOrStr] = Field(default=UNSET, alias="CustomAuthMode")
    """The operating mode of threat protection in custom authentication with Custom authentication challenge Lambda
    triggers."""


class AdvancedSecurityAdditionalFlowsTypeDict(TypedDict):
    custom_auth_mode: NotRequired[CustomAuthModeOrStr]
