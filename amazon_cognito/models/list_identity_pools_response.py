from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_pool_short_description import IdentityPoolShortDescription, IdentityPoolShortDescriptionDict


class ListIdentityPoolsResponse(SdkBaseModel):
    identity_pools: Optional[list[IdentityPoolShortDescription]] = Field(default=UNSET, alias="IdentityPools")
    """The identity pools returned by the ListIdentityPools action."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token."""


class ListIdentityPoolsResponseDict(TypedDict):
    identity_pools: NotRequired[list[IdentityPoolShortDescriptionDict]]
    next_token: NotRequired[str]
