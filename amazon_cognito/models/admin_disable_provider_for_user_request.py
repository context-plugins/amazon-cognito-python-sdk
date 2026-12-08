from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .provider_user_identifier_type import ProviderUserIdentifierType, ProviderUserIdentifierTypeDict


class AdminDisableProviderForUserRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete the user's linked identities."""

    user: ProviderUserIdentifierType = Field(alias="User")


class AdminDisableProviderForUserRequestDict(TypedDict):
    user_pool_id: str
    user: ProviderUserIdentifierTypeDict
