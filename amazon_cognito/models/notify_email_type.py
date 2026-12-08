from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotifyEmailType(SdkBaseModel):
    subject: str = Field(alias="Subject")
    """The subject of the threat protection email notification."""

    html_body: Optional[str] = Field(default=UNSET, alias="HtmlBody")
    """The body of an email notification formatted in HTML. Choose an HtmlBody or a TextBody to send an HTML-formatted
    or plaintext message, respectively."""

    text_body: Optional[str] = Field(default=UNSET, alias="TextBody")
    """The body of an email notification formatted in plaintext. Choose an HtmlBody or a TextBody to send an
    HTML-formatted or plaintext message, respectively."""


class NotifyEmailTypeDict(TypedDict):
    subject: str
    html_body: NotRequired[str]
    text_body: NotRequired[str]
