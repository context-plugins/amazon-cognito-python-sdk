from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.user_session_tracking_set_user_pool_session_configuration_response import (
    UserSessionTrackingSetUserPoolSessionConfigurationResponseOrStr,
)
from .user_pool_token_session_config_type import UserPoolTokenSessionConfigType, UserPoolTokenSessionConfigTypeDict


class SetUserPoolSessionConfigurationResponse(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that the session configuration was applied to."""

    user_session_tracking: Optional[UserSessionTrackingSetUserPoolSessionConfigurationResponseOrStr] = Field(
        default=UNSET, alias="UserSessionTracking"
    )
    """The session tracking setting that was applied to the user pool."""

    token_session: Optional[UserPoolTokenSessionConfigType] = Field(default=UNSET, alias="TokenSession")


class SetUserPoolSessionConfigurationResponseDict(TypedDict):
    user_pool_id: NotRequired[str]
    user_session_tracking: NotRequired[UserSessionTrackingSetUserPoolSessionConfigurationResponseOrStr]
    token_session: NotRequired[UserPoolTokenSessionConfigTypeDict]
