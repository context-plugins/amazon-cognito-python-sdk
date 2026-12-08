from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserPoolClientDescription(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The app client ID."""

    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that's associated with the app client."""

    client_name: Optional[str] = Field(default=UNSET, alias="ClientName")
    """The app client name."""


class UserPoolClientDescriptionDict(TypedDict):
    client_id: NotRequired[str]
    user_pool_id: NotRequired[str]
    client_name: NotRequired[str]
