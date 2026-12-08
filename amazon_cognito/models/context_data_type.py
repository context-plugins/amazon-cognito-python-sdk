from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_header import HttpHeader, HttpHeaderDict


class ContextDataType(SdkBaseModel):
    ip_address: str = Field(alias="IpAddress")
    """The source IP address of your user's device."""

    server_name: str = Field(alias="ServerName")
    """The name of your application's service endpoint."""

    server_path: str = Field(alias="ServerPath")
    """The path of your application's service endpoint."""

    http_headers: list[HttpHeader] = Field(alias="HttpHeaders")
    """The HTTP headers from your user's authentication request."""

    encoded_data: Optional[str] = Field(default=UNSET, alias="EncodedData")
    """Encoded device-fingerprint details that your app collected with the Amazon Cognito context data collection
    library. For more information, see Adding user device and session data to API requests."""


class ContextDataTypeDict(TypedDict):
    ip_address: str
    server_name: str
    server_path: str
    http_headers: list[HttpHeaderDict]
    encoded_data: NotRequired[str]
