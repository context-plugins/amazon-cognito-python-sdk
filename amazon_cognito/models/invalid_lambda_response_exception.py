from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidLambdaResponseException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when Amazon Cognito throws an invalid Lambda response exception."""


class InvalidLambdaResponseExceptionDict(TypedDict):
    message: NotRequired[str]
