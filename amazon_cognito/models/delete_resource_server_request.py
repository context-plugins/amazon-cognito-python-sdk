from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteResourceServerRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete the resource server."""

    identifier: str = Field(alias="Identifier")
    """The identifier of the resource server that you want to delete."""


class DeleteResourceServerRequestDict(TypedDict):
    user_pool_id: str
    identifier: str
