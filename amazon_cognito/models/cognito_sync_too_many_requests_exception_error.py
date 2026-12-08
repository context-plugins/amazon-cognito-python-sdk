from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncTooManyRequestsExceptionError(SdkBaseModel):
    message: str
    """Message returned by a TooManyRequestsException."""


class CognitoSyncTooManyRequestsExceptionErrorDict(TypedDict):
    message: str
