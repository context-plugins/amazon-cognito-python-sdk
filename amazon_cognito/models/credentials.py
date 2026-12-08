from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Credentials(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="AccessKeyId")
    """The Access Key portion of the credentials."""

    secret_key: Optional[str] = Field(default=UNSET, alias="SecretKey")
    """The Secret Access Key portion of the credentials"""

    session_token: Optional[str] = Field(default=UNSET, alias="SessionToken")
    """The Session Token portion of the credentials"""

    expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Expiration")
    """The date at which these credentials will expire."""


class CredentialsDict(TypedDict):
    access_key_id: NotRequired[str]
    secret_key: NotRequired[str]
    session_token: NotRequired[str]
    expiration: NotRequired[RFC3339DateTime]
