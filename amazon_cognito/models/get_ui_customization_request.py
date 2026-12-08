from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetUiCustomizationRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that you want to query for branding settings."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The ID of the app client that you want to query for branding settings."""


class GetUiCustomizationRequestDict(TypedDict):
    user_pool_id: str
    client_id: NotRequired[str]
