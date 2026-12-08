from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOpenIdTokenResponse(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID. Note that the IdentityId returned may not match the one passed on
    input."""

    token: Optional[str] = Field(default=UNSET, alias="Token")
    """An OpenID token, valid for 10 minutes."""


class GetOpenIdTokenResponseDict(TypedDict):
    identity_id: NotRequired[str]
    token: NotRequired[str]
