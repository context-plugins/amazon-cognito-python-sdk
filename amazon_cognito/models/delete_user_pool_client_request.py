from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserPoolClientRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete the client."""

    client_id: str = Field(alias="ClientId")
    """The ID of the user pool app client that you want to delete."""


class DeleteUserPoolClientRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
