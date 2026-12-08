from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by a ResourceNotFoundException."""


class CognitoIdentityResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
