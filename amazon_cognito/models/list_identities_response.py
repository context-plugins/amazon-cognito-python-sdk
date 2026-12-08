from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_description import IdentityDescription, IdentityDescriptionDict


class ListIdentitiesResponse(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    identities: Optional[list[IdentityDescription]] = Field(default=UNSET, alias="Identities")
    """An object containing a set of identities and associated mappings."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token."""


class ListIdentitiesResponseDict(TypedDict):
    identity_pool_id: NotRequired[str]
    identities: NotRequired[list[IdentityDescriptionDict]]
    next_token: NotRequired[str]
