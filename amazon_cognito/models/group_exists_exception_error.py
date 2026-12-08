from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class GroupExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
