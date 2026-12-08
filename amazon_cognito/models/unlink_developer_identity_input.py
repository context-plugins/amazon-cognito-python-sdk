from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnlinkDeveloperIdentityInput(SdkBaseModel):
    identity_id: str = Field(alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    developer_provider_name: str = Field(alias="DeveloperProviderName")
    """The "domain" by which Cognito will refer to your users."""

    developer_user_identifier: str = Field(alias="DeveloperUserIdentifier")
    """A unique ID used by your backend authentication process to identify a user."""


class UnlinkDeveloperIdentityInputDict(TypedDict):
    identity_id: str
    identity_pool_id: str
    developer_provider_name: str
    developer_user_identifier: str
