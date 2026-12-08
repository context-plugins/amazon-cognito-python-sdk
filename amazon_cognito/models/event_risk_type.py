from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.risk_decision import RiskDecisionOrStr
from .enums.risk_level import RiskLevelOrStr


class EventRiskType(SdkBaseModel):
    risk_decision: Optional[RiskDecisionOrStr] = Field(default=UNSET, alias="RiskDecision")
    """The action taken by adaptive authentication. If NoRisk, your user pool took no action. If AccountTakeover, your
    user pool applied the adaptive authentication automated response that you configured. If Block, your user pool
    prevented the attempt."""

    risk_level: Optional[RiskLevelOrStr] = Field(default=UNSET, alias="RiskLevel")
    """The risk level that adaptive authentication assessed for the authentication event."""

    compromised_credentials_detected: Optional[bool] = Field(default=UNSET, alias="CompromisedCredentialsDetected")
    """Indicates whether compromised credentials were detected during an authentication event."""


class EventRiskTypeDict(TypedDict):
    risk_decision: NotRequired[RiskDecisionOrStr]
    risk_level: NotRequired[RiskLevelOrStr]
    compromised_credentials_detected: NotRequired[bool]
