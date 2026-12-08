from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConcurrentModificationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message provided when the concurrent exception is thrown."""


class ConcurrentModificationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
