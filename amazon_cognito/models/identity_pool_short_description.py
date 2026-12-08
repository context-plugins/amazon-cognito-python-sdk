from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentityPoolShortDescription(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    identity_pool_name: Optional[str] = Field(default=UNSET, alias="IdentityPoolName")
    """A string that you provide."""


class IdentityPoolShortDescriptionDict(TypedDict):
    identity_pool_id: NotRequired[str]
    identity_pool_name: NotRequired[str]
