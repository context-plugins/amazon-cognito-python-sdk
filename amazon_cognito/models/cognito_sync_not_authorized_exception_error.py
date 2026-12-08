from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncNotAuthorizedExceptionError(SdkBaseModel):
    message: str
    """The message returned by a NotAuthorizedException."""


class CognitoSyncNotAuthorizedExceptionErrorDict(TypedDict):
    message: str
