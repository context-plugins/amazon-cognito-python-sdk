from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_verify_software_token_response import StatusVerifySoftwareTokenResponseOrStr


class VerifySoftwareTokenResponse(SdkBaseModel):
    status: Optional[StatusVerifySoftwareTokenResponseOrStr] = Field(default=UNSET, alias="Status")
    """Amazon Cognito can accept or reject the code that you provide. This response parameter indicates the success of
    TOTP verification. Some reasons that this operation might return an error are clock skew on the user's device and
    excessive retries."""

    session: Optional[str] = Field(default=UNSET, alias="Session")
    """This session ID satisfies an MFA_SETUP challenge. Supply the session ID in your challenge response."""


class VerifySoftwareTokenResponseDict(TypedDict):
    status: NotRequired[StatusVerifySoftwareTokenResponseOrStr]
    session: NotRequired[str]
