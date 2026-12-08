from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidEmailRoleAccessPolicyExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message returned when you have an unverified email address or the identity policy isn't set on an email
    address that Amazon Cognito can access."""


class InvalidEmailRoleAccessPolicyExceptionErrorDict(TypedDict):
    message: NotRequired[str]
