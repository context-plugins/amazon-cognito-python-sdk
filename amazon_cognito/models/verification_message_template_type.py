from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_email_option import DefaultEmailOptionOrStr


class VerificationMessageTemplateType(SdkBaseModel):
    sms_message: Optional[str] = Field(default=UNSET, alias="SmsMessage")
    """The template for SMS messages that Amazon Cognito sends to your users."""

    email_message: Optional[str] = Field(default=UNSET, alias="EmailMessage")
    """The template for email messages that Amazon Cognito sends to your users. You can set an EmailMessage template
    only if the value of EmailSendingAccount is DEVELOPER. When your EmailSendingAccount is DEVELOPER, your user pool
    sends email messages with your own Amazon SES configuration."""

    email_subject: Optional[str] = Field(default=UNSET, alias="EmailSubject")
    """The subject line for the email message template. You can set an EmailSubject template only if the value of
    EmailSendingAccount is DEVELOPER. When your EmailSendingAccount is DEVELOPER, your user pool sends email messages
    with your own Amazon SES configuration."""

    email_message_by_link: Optional[str] = Field(default=UNSET, alias="EmailMessageByLink")
    """The email message template for sending a confirmation link to the user. You can set an EmailMessageByLink
    template only if the value of EmailSendingAccount is DEVELOPER. When your EmailSendingAccount is DEVELOPER, your
    user pool sends email messages with your own Amazon SES configuration."""

    email_subject_by_link: Optional[str] = Field(default=UNSET, alias="EmailSubjectByLink")
    """The subject line for the email message template for sending a confirmation link to the user. You can set an
    EmailSubjectByLink template only if the value of EmailSendingAccount is DEVELOPER. When your EmailSendingAccount is
    DEVELOPER, your user pool sends email messages with your own Amazon SES configuration."""

    default_email_option: Optional[DefaultEmailOptionOrStr] = Field(default=UNSET, alias="DefaultEmailOption")
    """The configuration of verification emails to contain a clickable link or a verification code. For link, your
    template body must contain link text in the format {##Click here##}. "Click here" in the example is a customizable
    string. For code, your template body must contain a code placeholder in the format {####}."""


class VerificationMessageTemplateTypeDict(TypedDict):
    sms_message: NotRequired[str]
    email_message: NotRequired[str]
    email_subject: NotRequired[str]
    email_message_by_link: NotRequired[str]
    email_subject_by_link: NotRequired[str]
    default_email_option: NotRequired[DefaultEmailOptionOrStr]
