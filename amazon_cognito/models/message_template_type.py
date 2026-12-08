from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MessageTemplateType(SdkBaseModel):
    sms_message: Optional[str] = Field(default=UNSET, alias="SMSMessage")
    """The message template for SMS messages."""

    email_message: Optional[str] = Field(default=UNSET, alias="EmailMessage")
    """The message template for email messages. EmailMessage is allowed only if EmailSendingAccount is DEVELOPER."""

    email_subject: Optional[str] = Field(default=UNSET, alias="EmailSubject")
    """The subject line for email messages. EmailSubject is allowed only if EmailSendingAccount is DEVELOPER."""


class MessageTemplateTypeDict(TypedDict):
    sms_message: NotRequired[str]
    email_message: NotRequired[str]
    email_subject: NotRequired[str]
