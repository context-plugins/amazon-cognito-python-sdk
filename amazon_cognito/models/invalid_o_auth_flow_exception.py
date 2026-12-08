from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidOAuthFlowException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidOAuthFlowExceptionDict(TypedDict):
    message: NotRequired[str]
