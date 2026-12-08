from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .identity_provider_type import IdentityProviderType, IdentityProviderTypeDict


class DescribeIdentityProviderResponse(SdkBaseModel):
    identity_provider: IdentityProviderType = Field(alias="IdentityProvider")


class DescribeIdentityProviderResponseDict(TypedDict):
    identity_provider: IdentityProviderTypeDict
