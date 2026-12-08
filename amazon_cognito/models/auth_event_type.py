from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .challenge_response_type import ChallengeResponseType, ChallengeResponseTypeDict
from .enums.event_response import EventResponseOrStr
from .enums.event_type import EventTypeOrStr
from .event_context_data_type import EventContextDataType, EventContextDataTypeDict
from .event_feedback_type import EventFeedbackType, EventFeedbackTypeDict
from .event_risk_type import EventRiskType, EventRiskTypeDict


class AuthEventType(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """The event ID."""

    event_type: Optional[EventTypeOrStr] = Field(default=UNSET, alias="EventType")
    """The type of authentication event."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    event_response: Optional[EventResponseOrStr] = Field(default=UNSET, alias="EventResponse")
    """The event response."""

    event_risk: Optional[EventRiskType] = Field(default=UNSET, alias="EventRisk")
    challenge_responses: Optional[list[ChallengeResponseType]] = Field(default=UNSET, alias="ChallengeResponses")
    """A list of the challenges that the user was requested to answer, for example Password, and the result, for example
    Success."""

    event_context_data: Optional[EventContextDataType] = Field(default=UNSET, alias="EventContextData")
    event_feedback: Optional[EventFeedbackType] = Field(default=UNSET, alias="EventFeedback")


class AuthEventTypeDict(TypedDict):
    event_id: NotRequired[str]
    event_type: NotRequired[EventTypeOrStr]
    creation_date: NotRequired[RFC3339DateTime]
    event_response: NotRequired[EventResponseOrStr]
    event_risk: NotRequired[EventRiskTypeDict]
    challenge_responses: NotRequired[list[ChallengeResponseTypeDict]]
    event_context_data: NotRequired[EventContextDataTypeDict]
    event_feedback: NotRequired[EventFeedbackTypeDict]
