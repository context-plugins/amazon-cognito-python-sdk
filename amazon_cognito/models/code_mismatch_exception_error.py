from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeMismatchExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message provided when the code mismatch exception is thrown."""


class CodeMismatchExceptionErrorDict(TypedDict):
    message: NotRequired[str]
