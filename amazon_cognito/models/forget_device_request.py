from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ForgetDeviceRequest(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""

    device_key: str = Field(alias="DeviceKey")
    """The unique identifier, or device key, of the device that the user wants to forget."""


class ForgetDeviceRequestDict(TypedDict):
    access_token: NotRequired[str]
    device_key: str
