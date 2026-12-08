from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyRequestsException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when the Amazon Cognito service returns a too many requests exception."""


class TooManyRequestsExceptionDict(TypedDict):
    message: NotRequired[str]
