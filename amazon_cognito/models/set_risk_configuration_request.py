from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_takeover_risk_configuration_type import (
    AccountTakeoverRiskConfigurationType,
    AccountTakeoverRiskConfigurationTypeDict,
)
from .compromised_credentials_risk_configuration_type import (
    CompromisedCredentialsRiskConfigurationType,
    CompromisedCredentialsRiskConfigurationTypeDict,
)
from .risk_exception_configuration_type import RiskExceptionConfigurationType, RiskExceptionConfigurationTypeDict


class SetRiskConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to set a risk configuration. If you include UserPoolId in your request,
    don't include ClientId. When the client ID is null, the same risk configuration is applied to all the clients in the
    userPool. When you include both ClientId and UserPoolId, Amazon Cognito maps the configuration to the app client
    only."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The ID of the app client where you want to set a risk configuration. If ClientId is null, then the risk
    configuration is mapped to UserPoolId. When the client ID is null, the same risk configuration is applied to all the
    clients in the userPool. When you include a ClientId parameter, Amazon Cognito maps the configuration to the app
    client. When you include both ClientId and UserPoolId, Amazon Cognito maps the configuration to the app client
    only."""

    compromised_credentials_risk_configuration: Optional[CompromisedCredentialsRiskConfigurationType] = Field(
        default=UNSET, alias="CompromisedCredentialsRiskConfiguration"
    )
    account_takeover_risk_configuration: Optional[AccountTakeoverRiskConfigurationType] = Field(
        default=UNSET, alias="AccountTakeoverRiskConfiguration"
    )
    risk_exception_configuration: Optional[RiskExceptionConfigurationType] = Field(
        default=UNSET, alias="RiskExceptionConfiguration"
    )


class SetRiskConfigurationRequestDict(TypedDict):
    user_pool_id: str
    client_id: NotRequired[str]
    compromised_credentials_risk_configuration: NotRequired[CompromisedCredentialsRiskConfigurationTypeDict]
    account_takeover_risk_configuration: NotRequired[AccountTakeoverRiskConfigurationTypeDict]
    risk_exception_configuration: NotRequired[RiskExceptionConfigurationTypeDict]
