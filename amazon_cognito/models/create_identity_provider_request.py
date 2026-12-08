from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provider_type import ProviderTypeOrStr


class CreateIdentityProviderRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The Id of the user pool where you want to create an IdP."""

    provider_name: str = Field(alias="ProviderName")
    """The name that you want to assign to the IdP. You can pass the identity provider name in the identity_provider
    query parameter of requests to the Authorize endpoint to silently redirect to sign-in with the associated IdP."""

    provider_type: ProviderTypeOrStr = Field(alias="ProviderType")
    """The type of IdP that you want to add. Amazon Cognito supports OIDC, SAML 2.0, Login With Amazon, Sign In With
    Apple, Google, and Facebook IdPs."""

    provider_details: dict[str, str] = Field(alias="ProviderDetails")
    """The scopes, URLs, and identifiers for your external identity provider. The following examples describe the
    provider detail keys for each IdP type. These values and their schema are subject to change. Social IdP
    authorize_scopes values must match the values listed here. OpenID Connect (OIDC) Amazon Cognito accepts the
    following elements when it can't discover endpoint URLs from oidc_issuer: attributes_url, authorize_url, jwks_uri,
    token_url. Create or update request: "ProviderDetails": { "attributes_request_method": "GET", "attributes_url":
    "https://auth.example.com/userInfo", "authorize_scopes"""

    attribute_mapping: Optional[dict[str, str]] = Field(default=UNSET, alias="AttributeMapping")
    """A mapping of IdP attributes to standard and custom user pool attributes. Specify a user pool attribute as the key
    of the key-value pair, and the IdP attribute claim name as the value."""

    idp_identifiers: Optional[list[str]] = Field(default=UNSET, alias="IdpIdentifiers")
    """An array of IdP identifiers, for example "IdPIdentifiers": [ "MyIdP", "MyIdP2" ]. Identifiers are friendly names
    that you can pass in the idp_identifier query parameter of requests to the Authorize endpoint to silently redirect
    to sign-in with the associated IdP. Identifiers in a domain format also enable the use of email-address matching
    with SAML providers."""

    acr_mapping: Optional[dict[str, str]] = Field(default=UNSET, alias="AcrMapping")
    """A mapping between the authentication context class reference (ACR) levels of your user pool and the ACR values of
    the external OpenID Connect (OIDC) identity provider (IdP). The map is keyed by level, from Level1 through Level4,
    and each value is the ACR value that the IdP uses for the corresponding level. Amazon Cognito uses this mapping to
    translate a requested user pool ACR level to the value that the IdP expects, and to map an ACR value that the IdP
    returns back to a user pool level. When the IdP returns an ACR value that isn't mapped, Amazon Cognito resolves it
    to the lowest level. Only O"""


class CreateIdentityProviderRequestDict(TypedDict):
    user_pool_id: str
    provider_name: str
    provider_type: ProviderTypeOrStr
    provider_details: dict[str, str]
    attribute_mapping: NotRequired[dict[str, str]]
    idp_identifiers: NotRequired[list[str]]
    acr_mapping: NotRequired[dict[str, str]]
