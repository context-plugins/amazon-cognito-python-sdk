from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_type import AttributeType, AttributeTypeDict


class DeviceType(SdkBaseModel):
    device_key: Optional[str] = Field(default=UNSET, alias="DeviceKey")
    """The device key, for example us-west-2_EXAMPLE-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222."""

    device_attributes: Optional[list[AttributeType]] = Field(default=UNSET, alias="DeviceAttributes")
    """Metadata about a user's device, like name and last-access source IP."""

    device_create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeviceCreateDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    device_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeviceLastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    device_last_authenticated_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="DeviceLastAuthenticatedDate"
    )
    """The date when the user last signed in with the device."""


class DeviceTypeDict(TypedDict):
    device_key: NotRequired[str]
    device_attributes: NotRequired[list[AttributeTypeDict]]
    device_create_date: NotRequired[RFC3339DateTime]
    device_last_modified_date: NotRequired[RFC3339DateTime]
    device_last_authenticated_date: NotRequired[RFC3339DateTime]
