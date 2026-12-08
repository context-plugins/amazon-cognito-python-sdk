from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.event_action import EventActionOrStr


class AccountTakeoverActionType(SdkBaseModel):
    notify: bool = Field(alias="Notify")
    """Determines whether Amazon Cognito sends a user a notification message when your user pools assesses a user's
    session at the associated risk level."""

    event_action: EventActionOrStr = Field(alias="EventAction")
    """The action to take for the attempted account takeover action for the associated risk level. Valid values are as
    follows: BLOCK: Block the request. MFA_IF_CONFIGURED: Present an MFA challenge if possible. MFA is possible if the
    user pool has active MFA methods that the user can set up. For example, if the user pool only supports SMS message
    MFA but the user doesn't have a phone number attribute, MFA setup isn't possible. If MFA setup isn't possible, allow
    the request. MFA_REQUIRED: Present an MFA challenge if possible. Block the request if a user hasn't set up MFA. To
    sign in with required MFA,"""


class AccountTakeoverActionTypeDict(TypedDict):
    notify: bool
    event_action: EventActionOrStr
