from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeDeliveryFailureExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message sent when a verification code fails to deliver successfully."""


class CodeDeliveryFailureExceptionErrorDict(TypedDict):
    message: NotRequired[str]
