from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class UnprocessedIdentityId(SdkBaseModel):
    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The error code indicating the type of error that occurred."""


class UnprocessedIdentityIdDict(TypedDict):
    identity_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
