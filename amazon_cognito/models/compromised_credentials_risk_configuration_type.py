from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compromised_credentials_actions_type import (
    CompromisedCredentialsActionsType,
    CompromisedCredentialsActionsTypeDict,
)
from .enums.event_filter import EventFilterOrStr


class CompromisedCredentialsRiskConfigurationType(SdkBaseModel):
    event_filter: Optional[list[EventFilterOrStr]] = Field(default=UNSET, alias="EventFilter")
    """Settings for the sign-in activity where you want to configure compromised-credentials actions. Defaults to all
    events."""

    actions: CompromisedCredentialsActionsType = Field(alias="Actions")


class CompromisedCredentialsRiskConfigurationTypeDict(TypedDict):
    event_filter: NotRequired[list[EventFilterOrStr]]
    actions: CompromisedCredentialsActionsTypeDict
