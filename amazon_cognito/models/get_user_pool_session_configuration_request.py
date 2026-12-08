from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUserPoolSessionConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to retrieve the session configuration."""


class GetUserPoolSessionConfigurationRequestDict(TypedDict):
    user_pool_id: str
