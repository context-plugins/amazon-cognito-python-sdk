from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidLambdaFunctionOutputException(SdkBaseModel):
    message: str
    """A message returned when an InvalidLambdaFunctionOutputException occurs"""


class InvalidLambdaFunctionOutputExceptionDict(TypedDict):
    message: str
