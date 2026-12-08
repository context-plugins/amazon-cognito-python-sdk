from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOpenIdTokenForDeveloperIdentityResponse(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    token: Optional[str] = Field(default=UNSET, alias="Token")
    """An OpenID token."""


class GetOpenIdTokenForDeveloperIdentityResponseDict(TypedDict):
    identity_id: NotRequired[str]
    token: NotRequired[str]
