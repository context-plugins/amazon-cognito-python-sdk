from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_replica_type import UserPoolReplicaType, UserPoolReplicaTypeDict


class DeleteUserPoolReplicaResponse(SdkBaseModel):
    user_pool_replica: Optional[UserPoolReplicaType] = Field(default=UNSET, alias="UserPoolReplica")


class DeleteUserPoolReplicaResponseDict(TypedDict):
    user_pool_replica: NotRequired[UserPoolReplicaTypeDict]
