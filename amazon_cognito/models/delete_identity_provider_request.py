from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIdentityProviderRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete the identity provider."""

    provider_name: str = Field(alias="ProviderName")
    """The name of the IdP that you want to delete."""


class DeleteIdentityProviderRequestDict(TypedDict):
    user_pool_id: str
    provider_name: str
