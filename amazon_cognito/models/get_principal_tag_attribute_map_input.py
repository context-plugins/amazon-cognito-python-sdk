from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPrincipalTagAttributeMapInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """You can use this operation to get the ID of the Identity Pool you setup attribute mappings for."""

    identity_provider_name: str = Field(alias="IdentityProviderName")
    """You can use this operation to get the provider name."""


class GetPrincipalTagAttributeMapInputDict(TypedDict):
    identity_pool_id: str
    identity_provider_name: str
