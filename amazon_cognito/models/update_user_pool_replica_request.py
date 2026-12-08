from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_update_user_pool_replica_request import StatusUpdateUserPoolReplicaRequestOrStr


class UpdateUserPoolReplicaRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the replica to update."""

    region_name: str = Field(alias="RegionName")
    """The Amazon Web Services Region of the replica to update."""

    status: StatusUpdateUserPoolReplicaRequestOrStr = Field(alias="Status")
    """The status to set for the replica. Valid values are ACTIVE and INACTIVE."""


class UpdateUserPoolReplicaRequestDict(TypedDict):
    user_pool_id: str
    region_name: str
    status: StatusUpdateUserPoolReplicaRequestOrStr
