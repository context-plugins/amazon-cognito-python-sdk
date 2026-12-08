from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPrincipalTagAttributeMapResponse(SdkBaseModel):
    identity_pool_id: Optional[str] = Field(default=UNSET, alias="IdentityPoolId")
    """You can use this operation to get the ID of the Identity Pool you setup attribute mappings for."""

    identity_provider_name: Optional[str] = Field(default=UNSET, alias="IdentityProviderName")
    """You can use this operation to get the provider name."""

    use_defaults: Optional[bool] = Field(default=UNSET, alias="UseDefaults")
    """You can use this operation to list"""

    principal_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="PrincipalTags")
    """You can use this operation to add principal tags. The PrincipalTagsoperation enables you to reference user
    attributes in your IAM permissions policy."""


class GetPrincipalTagAttributeMapResponseDict(TypedDict):
    identity_pool_id: NotRequired[str]
    identity_provider_name: NotRequired[str]
    use_defaults: NotRequired[bool]
    principal_tags: NotRequired[dict[str, str]]
