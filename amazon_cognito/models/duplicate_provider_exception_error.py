from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateProviderExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicateProviderExceptionErrorDict(TypedDict):
    message: NotRequired[str]
