from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExternalServiceException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned by an ExternalServiceException"""


class ExternalServiceExceptionDict(TypedDict):
    message: NotRequired[str]
