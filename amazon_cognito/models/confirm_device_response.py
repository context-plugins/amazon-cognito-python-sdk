from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfirmDeviceResponse(SdkBaseModel):
    user_confirmation_necessary: Optional[bool] = Field(default=UNSET, alias="UserConfirmationNecessary")
    """When true, your user must confirm that they want to remember the device. Prompt the user for an answer. When
    false, immediately sets the device as remembered and eligible for device authentication. You can configure your user
    pool to always remember devices, in which case this response is false, or to allow users to opt in, in which case
    this response is true. Configure this option under Device tracking in the Sign-in menu of your user pool."""


class ConfirmDeviceResponseDict(TypedDict):
    user_confirmation_necessary: NotRequired[bool]
