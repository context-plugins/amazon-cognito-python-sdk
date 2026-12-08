from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MergeDeveloperIdentitiesInput(SdkBaseModel):
    source_user_identifier: str = Field(alias="SourceUserIdentifier")
    """User identifier for the source user. The value should be a DeveloperUserIdentifier."""

    destination_user_identifier: str = Field(alias="DestinationUserIdentifier")
    """User identifier for the destination user. The value should be a DeveloperUserIdentifier."""

    developer_provider_name: str = Field(alias="DeveloperProviderName")
    """The "domain" by which Cognito will refer to your users. This is a (pseudo) domain name that you provide while
    creating an identity pool. This name acts as a placeholder that allows your backend and the Cognito service to
    communicate about the developer provider. For the DeveloperProviderName, you can use letters as well as period (.),
    underscore (_), and dash (-)."""

    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""


class MergeDeveloperIdentitiesInputDict(TypedDict):
    source_user_identifier: str
    destination_user_identifier: str
    developer_provider_name: str
    identity_pool_id: str
