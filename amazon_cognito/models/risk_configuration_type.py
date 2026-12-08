from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .account_takeover_risk_configuration_type import (
    AccountTakeoverRiskConfigurationType,
    AccountTakeoverRiskConfigurationTypeDict,
)
from .compromised_credentials_risk_configuration_type import (
    CompromisedCredentialsRiskConfigurationType,
    CompromisedCredentialsRiskConfigurationTypeDict,
)
from .risk_exception_configuration_type import RiskExceptionConfigurationType, RiskExceptionConfigurationTypeDict


class RiskConfigurationType(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that has the risk configuration applied."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The app client where this configuration is applied. When this parameter isn't present, the risk configuration
    applies to all user pool app clients that don't have client-level settings."""

    compromised_credentials_risk_configuration: Optional[CompromisedCredentialsRiskConfigurationType] = Field(
        default=UNSET, alias="CompromisedCredentialsRiskConfiguration"
    )
    account_takeover_risk_configuration: Optional[AccountTakeoverRiskConfigurationType] = Field(
        default=UNSET, alias="AccountTakeoverRiskConfiguration"
    )
    risk_exception_configuration: Optional[RiskExceptionConfigurationType] = Field(
        default=UNSET, alias="RiskExceptionConfiguration"
    )
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class RiskConfigurationTypeDict(TypedDict):
    user_pool_id: NotRequired[str]
    client_id: NotRequired[str]
    compromised_credentials_risk_configuration: NotRequired[CompromisedCredentialsRiskConfigurationTypeDict]
    account_takeover_risk_configuration: NotRequired[AccountTakeoverRiskConfigurationTypeDict]
    risk_exception_configuration: NotRequired[RiskExceptionConfigurationTypeDict]
    last_modified_date: NotRequired[RFC3339DateTime]
