from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalErrorExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when Amazon Cognito throws an internal error exception."""


class InternalErrorExceptionErrorDict(TypedDict):
    message: NotRequired[str]
