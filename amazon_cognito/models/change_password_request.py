from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChangePasswordRequest(SdkBaseModel):
    previous_password: Optional[str] = Field(default=UNSET, alias="PreviousPassword")
    """The user's previous password. Required if the user has a password. If the user has no password and only signs in
    with passwordless authentication options, you can omit this parameter."""

    proposed_password: str = Field(alias="ProposedPassword")
    """A new password that you prompted the user to enter in your application."""

    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the user whose password you want to change."""


class ChangePasswordRequestDict(TypedDict):
    previous_password: NotRequired[str]
    proposed_password: str
    access_token: str
