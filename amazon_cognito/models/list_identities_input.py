from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIdentitiesInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    max_results: int = Field(alias="MaxResults")
    """The maximum number of identities to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token."""

    hide_disabled: Optional[bool] = Field(default=UNSET, alias="HideDisabled")
    """An optional boolean parameter that allows you to hide disabled identities. If omitted, the ListIdentities API
    will include disabled identities in the response."""


class ListIdentitiesInputDict(TypedDict):
    identity_pool_id: str
    max_results: int
    next_token: NotRequired[str]
    hide_disabled: NotRequired[bool]
