from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyRequestsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when the Amazon Cognito service returns a too many requests exception."""


class TooManyRequestsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
