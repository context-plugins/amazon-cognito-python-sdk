from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUserPoolClientSessionConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client where you want to retrieve the session configuration."""


class GetUserPoolClientSessionConfigurationRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
