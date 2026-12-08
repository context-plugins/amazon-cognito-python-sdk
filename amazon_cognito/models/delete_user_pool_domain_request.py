from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserPoolDomainRequest(SdkBaseModel):
    domain: str = Field(alias="Domain")
    """The domain that you want to delete. For custom domains, this is the fully-qualified domain name like
    auth.example.com. For Amazon Cognito prefix domains, this is the prefix alone, like myprefix."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to delete the domain."""


class DeleteUserPoolDomainRequestDict(TypedDict):
    domain: str
    user_pool_id: str
