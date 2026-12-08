from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncInvalidParameterException(SdkBaseModel):
    message: str
    """Message returned by InvalidParameterException."""


class CognitoSyncInvalidParameterExceptionDict(TypedDict):
    message: str
