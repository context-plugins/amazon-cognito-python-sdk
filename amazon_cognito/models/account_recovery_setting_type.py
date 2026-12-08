from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recovery_option_type import RecoveryOptionType, RecoveryOptionTypeDict


class AccountRecoverySettingType(SdkBaseModel):
    recovery_mechanisms: Optional[list[RecoveryOptionType]] = Field(default=UNSET, alias="RecoveryMechanisms")
    """The list of options and priorities for user message delivery in forgot-password operations. Sets or displays user
    pool preferences for email or SMS message priority, whether users should fall back to a second delivery method, and
    whether passwords should only be reset by administrators."""


class AccountRecoverySettingTypeDict(TypedDict):
    recovery_mechanisms: NotRequired[list[RecoveryOptionTypeDict]]
