from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserContextDataType(SdkBaseModel):
    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The source IP address of your user's device."""

    encoded_data: Optional[str] = Field(default=UNSET, alias="EncodedData")
    """Encoded device-fingerprint details that your app collected with the Amazon Cognito context data collection
    library. For more information, see Adding user device and session data to API requests."""


class UserContextDataTypeDict(TypedDict):
    ip_address: NotRequired[str]
    encoded_data: NotRequired[str]
