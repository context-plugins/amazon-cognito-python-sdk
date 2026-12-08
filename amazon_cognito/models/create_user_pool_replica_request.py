from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateUserPoolReplicaRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool to replicate."""

    region_name: str = Field(alias="RegionName")
    """The Amazon Web Services Region where you want to create the replica user pool."""

    user_pool_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="UserPoolTags")
    """A map of tags to assign to the replica user pool. Each tag consists of a key and an optional value, both of which
    you define. You can maintain tags independently on replica user pools."""


class CreateUserPoolReplicaRequestDict(TypedDict):
    user_pool_id: str
    region_name: str
    user_pool_tags: NotRequired[dict[str, str]]
