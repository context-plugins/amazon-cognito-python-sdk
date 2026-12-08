from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IdentityDescription(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    logins: Optional[list[str]] = Field(default=UNSET, alias="Logins")
    """The provider names."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """Date on which the identity was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """Date on which the identity was last modified."""


class IdentityDescriptionDict(TypedDict):
    identity_id: NotRequired[str]
    logins: NotRequired[list[str]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
