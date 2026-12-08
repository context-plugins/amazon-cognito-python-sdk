from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeRiskConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool with the risk configuration that you want to inspect. You can apply default risk
    configuration at the user pool level and further customize it from user pool defaults at the app-client level.
    Specify ClientId to inspect client-level configuration, or UserPoolId to inspect pool-level configuration."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The ID of the app client with the risk configuration that you want to inspect. You can apply default risk
    configuration at the user pool level and further customize it from user pool defaults at the app-client level.
    Specify ClientId to inspect client-level configuration, or UserPoolId to inspect pool-level configuration."""


class DescribeRiskConfigurationRequestDict(TypedDict):
    user_pool_id: str
    client_id: NotRequired[str]
