from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.name import NameOrStr


class RecoveryOptionType(SdkBaseModel):
    priority: int = Field(alias="Priority")
    """Your priority preference for using the specified attribute in account recovery. The highest priority is 1."""

    name: NameOrStr = Field(alias="Name")
    """The recovery method that this object sets a recovery option for."""


class RecoveryOptionTypeDict(TypedDict):
    priority: int
    name: NameOrStr
