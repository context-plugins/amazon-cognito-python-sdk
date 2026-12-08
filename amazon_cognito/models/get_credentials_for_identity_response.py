from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials import Credentials, CredentialsDict


class GetCredentialsForIdentityResponse(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")


class GetCredentialsForIdentityResponseDict(TypedDict):
    identity_id: NotRequired[str]
    credentials: NotRequired[CredentialsDict]
