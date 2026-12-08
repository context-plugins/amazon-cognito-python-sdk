from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeveloperUserAlreadyRegisteredExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """This developer user identifier is already registered with Cognito."""


class DeveloperUserAlreadyRegisteredExceptionErrorDict(TypedDict):
    message: NotRequired[str]
