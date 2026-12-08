from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.feedback_value import FeedbackValueOrStr


class EventFeedbackType(SdkBaseModel):
    feedback_value: FeedbackValueOrStr = Field(alias="FeedbackValue")
    """Your feedback to the authentication event. When you provide a FeedbackValue value of valid, you tell Amazon
    Cognito that you trust a user session where Amazon Cognito has evaluated some level of risk. When you provide a
    FeedbackValue value of invalid, you tell Amazon Cognito that you don't trust a user session, or you don't believe
    that Amazon Cognito evaluated a high-enough risk level."""

    provider: str = Field(alias="Provider")
    """The submitter of the event feedback. For example, if you submit event feedback in the Amazon Cognito console,
    this value is Admin."""

    feedback_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FeedbackDate")
    """The date that you or your user submitted the feedback."""


class EventFeedbackTypeDict(TypedDict):
    feedback_value: FeedbackValueOrStr
    provider: str
    feedback_date: NotRequired[RFC3339DateTime]
