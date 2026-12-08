from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncInternalErrorExceptionError(SdkBaseModel):
    message: str
    """Message returned by InternalErrorException."""


class CognitoSyncInternalErrorExceptionErrorDict(TypedDict):
    message: str
