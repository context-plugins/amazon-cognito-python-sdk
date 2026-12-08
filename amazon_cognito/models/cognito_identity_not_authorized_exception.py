from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CognitoIdentityNotAuthorizedException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by a NotAuthorizedException"""


class CognitoIdentityNotAuthorizedExceptionDict(TypedDict):
    message: NotRequired[str]
