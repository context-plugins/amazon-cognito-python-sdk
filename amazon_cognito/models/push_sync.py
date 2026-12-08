from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PushSync(SdkBaseModel):
    application_arns: Optional[list[str]] = Field(default=UNSET, alias="ApplicationArns")
    """List of SNS platform application ARNs that could be used by clients."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """A role configured to allow Cognito to call SNS on behalf of the developer."""


class PushSyncDict(TypedDict):
    application_arns: NotRequired[list[str]]
    role_arn: NotRequired[str]
