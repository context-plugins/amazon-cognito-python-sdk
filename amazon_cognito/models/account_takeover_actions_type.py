from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_takeover_action_type import AccountTakeoverActionType, AccountTakeoverActionTypeDict


class AccountTakeoverActionsType(SdkBaseModel):
    low_action: Optional[AccountTakeoverActionType] = Field(default=UNSET, alias="LowAction")
    medium_action: Optional[AccountTakeoverActionType] = Field(default=UNSET, alias="MediumAction")
    high_action: Optional[AccountTakeoverActionType] = Field(default=UNSET, alias="HighAction")


class AccountTakeoverActionsTypeDict(TypedDict):
    low_action: NotRequired[AccountTakeoverActionTypeDict]
    medium_action: NotRequired[AccountTakeoverActionTypeDict]
    high_action: NotRequired[AccountTakeoverActionTypeDict]
