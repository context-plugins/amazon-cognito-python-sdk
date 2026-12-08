from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncTooManyRequestsException(SdkBaseModel):
    message: str
    """Message returned by a TooManyRequestsException."""


class CognitoSyncTooManyRequestsExceptionDict(TypedDict):
    message: str
