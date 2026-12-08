from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityConcurrentModificationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by a ConcurrentModificationException."""


class CognitoIdentityConcurrentModificationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
