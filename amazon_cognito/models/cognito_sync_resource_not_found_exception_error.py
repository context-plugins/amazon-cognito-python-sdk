from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    """Message returned by a ResourceNotFoundException."""


class CognitoSyncResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
