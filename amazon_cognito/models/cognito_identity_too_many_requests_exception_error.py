from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityTooManyRequestsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Message returned by a TooManyRequestsException"""


class CognitoIdentityTooManyRequestsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
