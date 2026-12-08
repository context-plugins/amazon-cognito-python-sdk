from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityInternalErrorException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by an InternalErrorException."""


class CognitoIdentityInternalErrorExceptionDict(TypedDict):
    message: NotRequired[str]
