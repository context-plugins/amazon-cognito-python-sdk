from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnlinkIdentityInput(SdkBaseModel):
    identity_id: str = Field(alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    logins: dict[str, str] = Field(alias="Logins")
    """A set of optional name-value pairs that map provider names to provider tokens."""

    logins_to_remove: list[str] = Field(alias="LoginsToRemove")
    """Provider names to unlink from this identity."""


class UnlinkIdentityInputDict(TypedDict):
    identity_id: str
    logins: dict[str, str]
    logins_to_remove: list[str]
