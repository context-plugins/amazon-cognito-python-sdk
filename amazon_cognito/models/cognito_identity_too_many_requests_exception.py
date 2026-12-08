from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityTooManyRequestsException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Message returned by a TooManyRequestsException"""


class CognitoIdentityTooManyRequestsExceptionDict(TypedDict):
    message: NotRequired[str]
