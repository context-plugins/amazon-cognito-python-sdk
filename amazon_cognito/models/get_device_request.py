from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDeviceRequest(SdkBaseModel):
    device_key: str = Field(alias="DeviceKey")
    """The key of the device that you want to get information about."""

    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""


class GetDeviceRequestDict(TypedDict):
    device_key: str
    access_token: NotRequired[str]
