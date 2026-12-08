from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .log_configuration_type import LogConfigurationType, LogConfigurationTypeDict


class LogDeliveryConfigurationType(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you configured logging."""

    log_configurations: list[LogConfigurationType] = Field(alias="LogConfigurations")
    """A logging destination of a user pool. User pools can have multiple logging destinations for message-delivery and
    user-activity logs."""


class LogDeliveryConfigurationTypeDict(TypedDict):
    user_pool_id: str
    log_configurations: list[LogConfigurationTypeDict]
