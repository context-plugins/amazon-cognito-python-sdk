from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by a ResourceNotFoundException."""


class CognitoIdentityResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
