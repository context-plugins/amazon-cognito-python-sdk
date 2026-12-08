from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityInvalidParameterExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by an InvalidParameterException."""


class CognitoIdentityInvalidParameterExceptionErrorDict(TypedDict):
    message: NotRequired[str]
