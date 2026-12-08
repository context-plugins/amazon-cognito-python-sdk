from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncConcurrentModificationExceptionError(SdkBaseModel):
    message: str
    """The message returned by a ConcurrentModicationException."""


class CognitoSyncConcurrentModificationExceptionErrorDict(TypedDict):
    message: str
