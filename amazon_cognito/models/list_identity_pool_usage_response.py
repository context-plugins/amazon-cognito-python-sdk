from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_pool_usage import IdentityPoolUsage, IdentityPoolUsageDict


class ListIdentityPoolUsageResponse(SdkBaseModel):
    identity_pool_usages: Optional[list[IdentityPoolUsage]] = Field(default=UNSET, alias="IdentityPoolUsages")
    """Usage information for the identity pools."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """Total number of identities for the identity pool."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token for obtaining the next page of results."""


class ListIdentityPoolUsageResponseDict(TypedDict):
    identity_pool_usages: NotRequired[list[IdentityPoolUsageDict]]
    max_results: NotRequired[int]
    count: NotRequired[int]
    next_token: NotRequired[str]
