from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_takeover_actions_type import AccountTakeoverActionsType, AccountTakeoverActionsTypeDict
from .notify_configuration_type import NotifyConfigurationType, NotifyConfigurationTypeDict


class AccountTakeoverRiskConfigurationType(SdkBaseModel):
    notify_configuration: Optional[NotifyConfigurationType] = Field(default=UNSET, alias="NotifyConfiguration")
    actions: AccountTakeoverActionsType = Field(alias="Actions")


class AccountTakeoverRiskConfigurationTypeDict(TypedDict):
    notify_configuration: NotRequired[NotifyConfigurationTypeDict]
    actions: AccountTakeoverActionsTypeDict
