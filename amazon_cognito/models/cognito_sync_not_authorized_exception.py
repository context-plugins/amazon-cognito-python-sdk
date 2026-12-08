from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoSyncNotAuthorizedException(SdkBaseModel):
    message: str
    """The message returned by a NotAuthorizedException."""


class CognitoSyncNotAuthorizedExceptionDict(TypedDict):
    message: str
