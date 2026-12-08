from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SetPrincipalTagAttributeMapInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """The ID of the Identity Pool you want to set attribute mappings for."""

    identity_provider_name: str = Field(alias="IdentityProviderName")
    """The provider name you want to use for attribute mappings."""

    use_defaults: Optional[bool] = Field(default=UNSET, alias="UseDefaults")
    """You can use this operation to use default (username and clientID) attribute mappings."""

    principal_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="PrincipalTags")
    """You can use this operation to add principal tags."""


class SetPrincipalTagAttributeMapInputDict(TypedDict):
    identity_pool_id: str
    identity_provider_name: str
    use_defaults: NotRequired[bool]
    principal_tags: NotRequired[dict[str, str]]
