from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailMfaConfigType(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The template for the email messages that your user pool sends to users with codes for MFA and sign-in with email
    OTPs. The message must contain the {####} placeholder. In the message, Amazon Cognito replaces this placeholder with
    the code. If you don't provide this parameter, Amazon Cognito sends messages in the default format."""

    subject: Optional[str] = Field(default=UNSET, alias="Subject")
    """The subject of the email messages that your user pool sends to users with codes for MFA and email OTP sign-in."""


class EmailMfaConfigTypeDict(TypedDict):
    message: NotRequired[str]
    subject: NotRequired[str]
