from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.event_action_compromised_credentials_actions_type import EventActionCompromisedCredentialsActionsTypeOrStr


class CompromisedCredentialsActionsType(SdkBaseModel):
    event_action: EventActionCompromisedCredentialsActionsTypeOrStr = Field(alias="EventAction")
    """The action that Amazon Cognito takes when it detects compromised credentials."""


class CompromisedCredentialsActionsTypeDict(TypedDict):
    event_action: EventActionCompromisedCredentialsActionsTypeOrStr
