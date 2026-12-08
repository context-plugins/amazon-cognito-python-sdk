from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncResourceConflictExceptionError(SdkBaseModel):
    message: str
    """The message returned by a ResourceConflictException."""


class CognitoSyncResourceConflictExceptionErrorDict(TypedDict):
    message: str
