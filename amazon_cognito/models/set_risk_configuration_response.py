from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .risk_configuration_type import RiskConfigurationType, RiskConfigurationTypeDict


class SetRiskConfigurationResponse(SdkBaseModel):
    risk_configuration: RiskConfigurationType = Field(alias="RiskConfiguration")


class SetRiskConfigurationResponseDict(TypedDict):
    risk_configuration: RiskConfigurationTypeDict
