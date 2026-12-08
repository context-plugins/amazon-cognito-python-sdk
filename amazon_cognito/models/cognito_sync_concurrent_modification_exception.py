from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncConcurrentModificationException(SdkBaseModel):
    message: str
    """The message returned by a ConcurrentModicationException."""


class CognitoSyncConcurrentModificationExceptionDict(TypedDict):
    message: str
