from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceConflictException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by a ResourceConflictException."""


class ResourceConflictExceptionDict(TypedDict):
    message: NotRequired[str]
