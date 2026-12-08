from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ClientSecretDescriptorType(SdkBaseModel):
    client_secret_id: Optional[str] = Field(default=UNSET, alias="ClientSecretId")
    """The unique identifier for the client secret. This identifier follows the format --."""

    client_secret_value: Optional[str] = Field(default=UNSET, alias="ClientSecretValue")
    """The actual secret value. This is only returned when creating a new secret and only if Amazon Cognito generated
    the secret. For custom secrets that you provide, this field is not included in the response."""

    client_secret_create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ClientSecretCreateDate")
    """The date and time when the client secret was created."""


class ClientSecretDescriptorTypeDict(TypedDict):
    client_secret_id: NotRequired[str]
    client_secret_value: NotRequired[str]
    client_secret_create_date: NotRequired[RFC3339DateTime]
