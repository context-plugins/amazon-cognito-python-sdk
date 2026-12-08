from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaThrottledException(SdkBaseModel):
    message: str
    """A message returned when an LambdaThrottledException is thrown"""


class LambdaThrottledExceptionDict(TypedDict):
    message: str
