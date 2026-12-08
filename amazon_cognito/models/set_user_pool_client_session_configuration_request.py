from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .client_sso_session_config_type import ClientSsoSessionConfigType, ClientSsoSessionConfigTypeDict


class SetUserPoolClientSessionConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client that you want to configure."""

    sso_session: ClientSsoSessionConfigType = Field(alias="SSOSession")


class SetUserPoolClientSessionConfigurationRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    sso_session: ClientSsoSessionConfigTypeDict
