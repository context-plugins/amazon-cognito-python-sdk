from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_security_additional_flows_type import (
    AdvancedSecurityAdditionalFlowsType,
    AdvancedSecurityAdditionalFlowsTypeDict,
)
from .enums.advanced_security_mode import AdvancedSecurityModeOrStr


class UserPoolAddOnsType(SdkBaseModel):
    advanced_security_mode: AdvancedSecurityModeOrStr = Field(alias="AdvancedSecurityMode")
    """The operating mode of threat protection for standard authentication types in your user pool, including
    username-password and secure remote password (SRP) authentication."""

    advanced_security_additional_flows: Optional[AdvancedSecurityAdditionalFlowsType] = Field(
        default=UNSET, alias="AdvancedSecurityAdditionalFlows"
    )


class UserPoolAddOnsTypeDict(TypedDict):
    advanced_security_mode: AdvancedSecurityModeOrStr
    advanced_security_additional_flows: NotRequired[AdvancedSecurityAdditionalFlowsTypeDict]
