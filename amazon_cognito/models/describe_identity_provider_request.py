from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeIdentityProviderRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that has the IdP that you want to describe.."""

    provider_name: str = Field(alias="ProviderName")
    """The name of the IdP that you want to describe."""


class DescribeIdentityProviderRequestDict(TypedDict):
    user_pool_id: str
    provider_name: str
