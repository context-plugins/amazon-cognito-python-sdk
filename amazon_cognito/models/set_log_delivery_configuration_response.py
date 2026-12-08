from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_delivery_configuration_type import LogDeliveryConfigurationType, LogDeliveryConfigurationTypeDict


class SetLogDeliveryConfigurationResponse(SdkBaseModel):
    log_delivery_configuration: Optional[LogDeliveryConfigurationType] = Field(
        default=UNSET, alias="LogDeliveryConfiguration"
    )


class SetLogDeliveryConfigurationResponseDict(TypedDict):
    log_delivery_configuration: NotRequired[LogDeliveryConfigurationTypeDict]
