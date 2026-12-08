from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_pool_replica_type import UserPoolReplicaType, UserPoolReplicaTypeDict


class ListUserPoolReplicasResponse(SdkBaseModel):
    user_pool_replicas: Optional[list[UserPoolReplicaType]] = Field(default=UNSET, alias="UserPoolReplicas")
    """A list of user pool replicas, including information about their status, role, and Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token for retrieving the next page of results. If this value is null, there are no more results to
    retrieve."""


class ListUserPoolReplicasResponseDict(TypedDict):
    user_pool_replicas: NotRequired[list[UserPoolReplicaTypeDict]]
    next_token: NotRequired[str]
