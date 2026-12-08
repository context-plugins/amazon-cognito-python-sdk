from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidLambdaFunctionOutputExceptionError(SdkBaseModel):
    message: str
    """A message returned when an InvalidLambdaFunctionOutputException occurs"""


class InvalidLambdaFunctionOutputExceptionErrorDict(TypedDict):
    message: str
