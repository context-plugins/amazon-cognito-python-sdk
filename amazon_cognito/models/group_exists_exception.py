from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class GroupExistsExceptionDict(TypedDict):
    message: NotRequired[str]
