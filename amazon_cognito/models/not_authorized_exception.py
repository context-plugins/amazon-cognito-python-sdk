from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotAuthorizedException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when the Amazon Cognito service returns a not authorized exception."""


class NotAuthorizedExceptionDict(TypedDict):
    message: NotRequired[str]
