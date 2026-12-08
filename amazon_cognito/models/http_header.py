from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpHeader(SdkBaseModel):
    header_name: Optional[str] = Field(default=UNSET, alias="headerName")
    """The header name."""

    header_value: Optional[str] = Field(default=UNSET, alias="headerValue")
    """The header value."""


class HttpHeaderDict(TypedDict):
    header_name: NotRequired[str]
    header_value: NotRequired[str]
