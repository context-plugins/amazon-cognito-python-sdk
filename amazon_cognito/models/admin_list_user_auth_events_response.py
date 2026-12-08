from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auth_event_type import AuthEventType, AuthEventTypeDict


class AdminListUserAuthEventsResponse(SdkBaseModel):
    auth_events: Optional[list[AuthEventType]] = Field(default=UNSET, alias="AuthEvents")
    """The response object. It includes the EventID, EventType, CreationDate, EventRisk, and EventResponse."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The identifier that Amazon Cognito returned with the previous request to this operation. When you include a
    pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token,
    you can paginate through the full list of items."""


class AdminListUserAuthEventsResponseDict(TypedDict):
    auth_events: NotRequired[list[AuthEventTypeDict]]
    next_token: NotRequired[str]
