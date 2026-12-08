from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .provider_user_identifier_type import ProviderUserIdentifierType, ProviderUserIdentifierTypeDict


class AdminLinkProviderForUserRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to link a federated identity."""

    destination_user: ProviderUserIdentifierType = Field(alias="DestinationUser")
    source_user: ProviderUserIdentifierType = Field(alias="SourceUser")


class AdminLinkProviderForUserRequestDict(TypedDict):
    user_pool_id: str
    destination_user: ProviderUserIdentifierTypeDict
    source_user: ProviderUserIdentifierTypeDict
