from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when the Amazon Cognito service throws an invalid parameter exception."""

    reason_code: Optional[str] = Field(default=UNSET, alias="reasonCode")
    """The reason code of the exception."""


class InvalidParameterExceptionDict(TypedDict):
    message: NotRequired[str]
    reason_code: NotRequired[str]
