from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncInternalErrorException(SdkBaseModel):
    message: str
    """Message returned by InternalErrorException."""


class CognitoSyncInternalErrorExceptionDict(TypedDict):
    message: str
