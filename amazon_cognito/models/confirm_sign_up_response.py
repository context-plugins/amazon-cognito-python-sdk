from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfirmSignUpResponse(SdkBaseModel):
    session: Optional[str] = Field(default=UNSET, alias="Session")
    """A session identifier that you can use to immediately sign in the confirmed user. You can automatically sign users
    in with the one-time password that they provided in a successful ConfirmSignUp request."""


class ConfirmSignUpResponseDict(TypedDict):
    session: NotRequired[str]
