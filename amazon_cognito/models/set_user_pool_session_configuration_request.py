from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.user_session_tracking_set_user_pool_session_configuration_request import (
    UserSessionTrackingSetUserPoolSessionConfigurationRequestOrStr,
)
from .user_pool_token_session_config_type import UserPoolTokenSessionConfigType, UserPoolTokenSessionConfigTypeDict


class SetUserPoolSessionConfigurationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to configure session tracking."""

    user_session_tracking: UserSessionTrackingSetUserPoolSessionConfigurationRequestOrStr = Field(
        alias="UserSessionTracking"
    )
    """Specifies whether Amazon Cognito tracks sessions for users in the user pool. Set this value to ENABLED to turn on
    server-side session tracking, or DISABLED to turn it off. When you set this value to DISABLED while the user pool
    remains active, existing client-level session configurations are retained but dormant, and are reactivated when you
    enable tracking again."""

    token_session: UserPoolTokenSessionConfigType = Field(alias="TokenSession")


class SetUserPoolSessionConfigurationRequestDict(TypedDict):
    user_pool_id: str
    user_session_tracking: UserSessionTrackingSetUserPoolSessionConfigurationRequestOrStr
    token_session: UserPoolTokenSessionConfigTypeDict
