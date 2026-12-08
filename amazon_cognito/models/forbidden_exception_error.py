from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ForbiddenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when WAF doesn't allow your request based on a web ACL that's associated with your user
    pool."""


class ForbiddenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
