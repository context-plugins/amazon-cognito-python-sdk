from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_sso_session_config_type import ClientSsoSessionConfigType, ClientSsoSessionConfigTypeDict


class SetUserPoolClientSessionConfigurationResponse(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that contains the app client."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The ID of the app client that the session configuration was applied to."""

    sso_session: Optional[ClientSsoSessionConfigType] = Field(default=UNSET, alias="SSOSession")


class SetUserPoolClientSessionConfigurationResponseDict(TypedDict):
    user_pool_id: NotRequired[str]
    client_id: NotRequired[str]
    sso_session: NotRequired[ClientSsoSessionConfigTypeDict]
