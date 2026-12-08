from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.user_session_tracking import UserSessionTrackingOrStr
from .user_pool_token_session_config_type import UserPoolTokenSessionConfigType, UserPoolTokenSessionConfigTypeDict


class GetUserPoolSessionConfigurationResponse(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that the session configuration applies to."""

    user_session_tracking: Optional[UserSessionTrackingOrStr] = Field(default=UNSET, alias="UserSessionTracking")
    """Indicates whether session tracking is enabled for the user pool."""

    token_session: Optional[UserPoolTokenSessionConfigType] = Field(default=UNSET, alias="TokenSession")


class GetUserPoolSessionConfigurationResponseDict(TypedDict):
    user_pool_id: NotRequired[str]
    user_session_tracking: NotRequired[UserSessionTrackingOrStr]
    token_session: NotRequired[UserPoolTokenSessionConfigTypeDict]
