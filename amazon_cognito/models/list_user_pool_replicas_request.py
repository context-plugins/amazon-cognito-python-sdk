from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUserPoolReplicasRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool for which to list replicas."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token for retrieving the next page of results. If this parameter is omitted, the operation returns
    the first page of results."""


class ListUserPoolReplicasRequestDict(TypedDict):
    user_pool_id: str
    next_token: NotRequired[str]
