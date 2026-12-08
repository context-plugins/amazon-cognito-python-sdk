from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_description_type import SessionDescriptionType, SessionDescriptionTypeDict


class AdminListUserSessionsResponse(SdkBaseModel):
    sessions: Optional[list[SessionDescriptionType]] = Field(default=UNSET, alias="Sessions")
    """A list of the user's active sessions. Each element describes one token session or SSO session."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to use in a subsequent request to retrieve the next page of results."""


class AdminListUserSessionsResponseDict(TypedDict):
    sessions: NotRequired[list[SessionDescriptionTypeDict]]
    next_token: NotRequired[str]
