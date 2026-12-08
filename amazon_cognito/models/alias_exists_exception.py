from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AliasExistsException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message that Amazon Cognito sends to the user when the value of an alias attribute is already linked to
    another user profile."""


class AliasExistsExceptionDict(TypedDict):
    message: NotRequired[str]
