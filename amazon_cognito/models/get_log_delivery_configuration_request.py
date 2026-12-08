from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLogDeliveryConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that has the logging configuration that you want to view."""


class GetLogDeliveryConfigurationRequestDict(TypedDict):
    user_pool_id: str
