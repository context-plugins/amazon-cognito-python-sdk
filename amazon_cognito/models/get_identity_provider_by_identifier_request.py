from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIdentityProviderByIdentifierRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to get information about the IdP."""

    idp_identifier: str = Field(alias="IdpIdentifier")
    """The identifier that you assigned to your user pool. The identifier is an alternative name for an IdP that is
    distinct from the IdP name. For example, an IdP with a name of MyIdP might have an identifier of the email domain
    example.com."""


class GetIdentityProviderByIdentifierRequestDict(TypedDict):
    user_pool_id: str
    idp_identifier: str
