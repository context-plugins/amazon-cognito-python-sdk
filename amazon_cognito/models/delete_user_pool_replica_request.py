from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserPoolReplicaRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the replica to delete."""

    region_name: str = Field(alias="RegionName")
    """The Amazon Web Services Region of the replica to delete."""


class DeleteUserPoolReplicaRequestDict(TypedDict):
    user_pool_id: str
    region_name: str
