from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaThrottledExceptionError(SdkBaseModel):
    message: str
    """A message returned when an LambdaThrottledException is thrown"""


class LambdaThrottledExceptionErrorDict(TypedDict):
    message: str
