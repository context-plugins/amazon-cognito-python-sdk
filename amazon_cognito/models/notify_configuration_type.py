from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notify_email_type import NotifyEmailType, NotifyEmailTypeDict


class NotifyConfigurationType(SdkBaseModel):
    from_: Optional[str] = Field(default=UNSET, alias="From")
    """The email address that sends the email message. The address must be either individually verified with Amazon
    Simple Email Service, or from a domain that has been verified with Amazon SES."""

    reply_to: Optional[str] = Field(default=UNSET, alias="ReplyTo")
    """The reply-to email address of an email template. Can be an email address in the format admin@example.com or
    Administrator ."""

    source_arn: str = Field(alias="SourceArn")
    """The Amazon Resource Name (ARN) of the identity that is associated with the sending authorization policy. This
    identity permits Amazon Cognito to send for the email address specified in the From parameter."""

    block_email: Optional[NotifyEmailType] = Field(default=UNSET, alias="BlockEmail")
    no_action_email: Optional[NotifyEmailType] = Field(default=UNSET, alias="NoActionEmail")
    mfa_email: Optional[NotifyEmailType] = Field(default=UNSET, alias="MfaEmail")


class NotifyConfigurationTypeDict(TypedDict):
    from_: NotRequired[str]
    reply_to: NotRequired[str]
    source_arn: str
    block_email: NotRequired[NotifyEmailTypeDict]
    no_action_email: NotRequired[NotifyEmailTypeDict]
    mfa_email: NotRequired[NotifyEmailTypeDict]
