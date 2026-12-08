from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.feedback_value import FeedbackValueOrStr


class AdminUpdateAuthEventFeedbackRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to submit authentication-event feedback."""

    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    event_id: str = Field(alias="EventId")
    """The ID of the threat protection authentication event that you want to update."""

    feedback_value: FeedbackValueOrStr = Field(alias="FeedbackValue")
    """Your feedback to the authentication event. When you provide a FeedbackValue value of valid, you tell Amazon
    Cognito that you trust a user session where Amazon Cognito has evaluated some level of risk. When you provide a
    FeedbackValue value of invalid, you tell Amazon Cognito that you don't trust a user session, or you don't believe
    that Amazon Cognito evaluated a high-enough risk level."""


class AdminUpdateAuthEventFeedbackRequestDict(TypedDict):
    user_pool_id: str
    username: str
    event_id: str
    feedback_value: FeedbackValueOrStr
