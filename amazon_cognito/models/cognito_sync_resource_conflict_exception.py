from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncResourceConflictException(SdkBaseModel):
    message: str
    """The message returned by a ResourceConflictException."""


class CognitoSyncResourceConflictExceptionDict(TypedDict):
    message: str
