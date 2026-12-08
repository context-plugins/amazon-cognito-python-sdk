from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeveloperUserAlreadyRegisteredException(SdkBaseModel):
    message: Optional[str] = UNSET
    """This developer user identifier is already registered with Cognito."""


class DeveloperUserAlreadyRegisteredExceptionDict(TypedDict):
    message: NotRequired[str]
