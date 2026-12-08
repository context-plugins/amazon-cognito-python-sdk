from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidLambdaResponseExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when Amazon Cognito throws an invalid Lambda response exception."""


class InvalidLambdaResponseExceptionErrorDict(TypedDict):
    message: NotRequired[str]
