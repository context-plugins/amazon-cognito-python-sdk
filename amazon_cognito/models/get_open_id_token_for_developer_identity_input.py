from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOpenIdTokenForDeveloperIdentityInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    logins: dict[str, str] = Field(alias="Logins")
    """A set of optional name-value pairs that map provider names to provider tokens. Each name-value pair represents a
    user from a public provider or developer provider. If the user is from a developer provider, the name-value pair
    will follow the syntax "developer_provider_name": "developer_user_identifier". The developer provider is the
    "domain" by which Cognito will refer to your users; you provided this domain while creating/updating the identity
    pool. The developer user identifier is an identifier from your backend that uniquely identifies a user. When you
    create an identity pool, you can speci"""

    principal_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="PrincipalTags")
    """Use this operation to configure attribute mappings for custom providers."""

    token_duration: Optional[int] = Field(default=UNSET, alias="TokenDuration")
    """The expiration time of the token, in seconds. You can specify a custom expiration time for the token so that you
    can cache it. If you don't provide an expiration time, the token is valid for 15 minutes. You can exchange the token
    with Amazon STS for temporary Amazon Web Services credentials, which are valid for a maximum of one hour. The
    maximum token duration you can set is 24 hours. You should take care in setting the expiration time for a token, as
    there are significant security implications: an attacker could use a leaked token to access your Amazon Web Services
    resources for the token's d"""


class GetOpenIdTokenForDeveloperIdentityInputDict(TypedDict):
    identity_pool_id: str
    identity_id: NotRequired[str]
    logins: dict[str, str]
    principal_tags: NotRequired[dict[str, str]]
    token_duration: NotRequired[int]
