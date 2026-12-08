from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .log_configuration_type import LogConfigurationType, LogConfigurationTypeDict


class SetLogDeliveryConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to configure logging."""

    log_configurations: list[LogConfigurationType] = Field(alias="LogConfigurations")
    """A collection of the logging configurations for a user pool."""


class SetLogDeliveryConfigurationRequestDict(TypedDict):
    user_pool_id: str
    log_configurations: list[LogConfigurationTypeDict]
