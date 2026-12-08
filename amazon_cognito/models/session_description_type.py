from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.session_type import SessionTypeOrStr
from .session_location_type import SessionLocationType, SessionLocationTypeDict


class SessionDescriptionType(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The unique identifier for the session. This is a 28-character string of lowercase letters and digits, prefixed
    with tkn for a token session or sso for an SSO session."""

    session_type: Optional[SessionTypeOrStr] = Field(default=UNSET, alias="SessionType")
    """The type of the session. Valid values are TOKEN and SSO."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The ID of the app client that the session belongs to."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time when the session was created."""

    last_active_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastActiveDate")
    """The date and time of the most recent activity on the session. For a token session, this is the most recent token
    refresh or rotation; a new authentication creates a new token session rather than updating an existing one. For an
    SSO session, this is the most recent authentication, token grant, or token rotation."""

    device_type: Optional[str] = Field(default=UNSET, alias="DeviceType")
    """A description of the device associated with the most recent activity on the session, derived from the parsed user
    agent (operating system and browser or app). Amazon Cognito overwrites this value on each sign-in, refresh, and
    rotation. The value can be unknown. The maximum length is 1,024 characters."""

    last_ip_address: Optional[str] = Field(default=UNSET, alias="LastIPAddress")
    """The IP address associated with the most recent activity on the session. Amazon Cognito overwrites this value on
    each refresh and rotation. The maximum length is 128 characters."""

    last_location: Optional[SessionLocationType] = Field(default=UNSET, alias="LastLocation")
    origin_session_id: Optional[str] = Field(default=UNSET, alias="OriginSessionId")
    """For a token session, the ID of the SSO session that the token session originated from. This value is null for
    sessions that were initiated through the API and didn't come through an SSO session. Amazon Cognito returns this
    value for token sessions only."""

    is_current_session: Optional[bool] = Field(default=UNSET, alias="IsCurrentSession")
    """Specifies whether this session matches the access token supplied in the request. This value is always false for
    the AdminListUserSessions operation, which doesn't take an access token."""


class SessionDescriptionTypeDict(TypedDict):
    session_id: NotRequired[str]
    session_type: NotRequired[SessionTypeOrStr]
    client_id: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    last_active_date: NotRequired[RFC3339DateTime]
    device_type: NotRequired[str]
    last_ip_address: NotRequired[str]
    last_location: NotRequired[SessionLocationTypeDict]
    origin_session_id: NotRequired[str]
    is_current_session: NotRequired[bool]
