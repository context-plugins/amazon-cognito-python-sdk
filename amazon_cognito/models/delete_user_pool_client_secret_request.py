from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserPoolClientSecretRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client."""

    client_id: str = Field(alias="ClientId")
    """The ID of the app client from which you want to delete the secret."""

    client_secret_id: str = Field(alias="ClientSecretId")
    """The unique identifier of the client secret you want to delete."""


class DeleteUserPoolClientSecretRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    client_secret_id: str
