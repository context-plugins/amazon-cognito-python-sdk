from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncResourceNotFoundException(SdkBaseModel):
    message: str
    """Message returned by a ResourceNotFoundException."""


class CognitoSyncResourceNotFoundExceptionDict(TypedDict):
    message: str
