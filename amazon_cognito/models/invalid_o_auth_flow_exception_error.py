from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidOAuthFlowExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidOAuthFlowExceptionErrorDict(TypedDict):
    message: NotRequired[str]
