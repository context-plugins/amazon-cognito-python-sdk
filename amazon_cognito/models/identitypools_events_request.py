from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitypoolsEventsRequest(SdkBaseModel):
    events: dict[str, str] = Field(alias="Events")
    """The events to configure"""


class IdentitypoolsEventsRequestDict(TypedDict):
    events: dict[str, str]
