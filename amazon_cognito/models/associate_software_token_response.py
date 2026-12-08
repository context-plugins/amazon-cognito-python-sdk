from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateSoftwareTokenResponse(SdkBaseModel):
    secret_code: Optional[str] = Field(default=UNSET, alias="SecretCode")
    """A unique generated shared secret code that is used by the TOTP algorithm to generate a one-time code."""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """The session identifier that maintains the state of authentication requests and challenge responses."""


class AssociateSoftwareTokenResponseDict(TypedDict):
    secret_code: NotRequired[str]
    session: NotRequired[str]
