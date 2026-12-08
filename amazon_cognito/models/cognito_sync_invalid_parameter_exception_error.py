from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncInvalidParameterExceptionError(SdkBaseModel):
    message: str
    """Message returned by InvalidParameterException."""


class CognitoSyncInvalidParameterExceptionErrorDict(TypedDict):
    message: str
