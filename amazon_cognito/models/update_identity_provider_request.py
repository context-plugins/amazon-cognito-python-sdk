from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateIdentityProviderRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The Id of the user pool where you want to update your IdP."""

    provider_name: str = Field(alias="ProviderName")
    """The name of the IdP that you want to update. You can pass the identity provider name in the identity_provider
    query parameter of requests to the Authorize endpoint to silently redirect to sign-in with the associated IdP."""

    provider_details: Optional[dict[str, str]] = Field(default=UNSET, alias="ProviderDetails")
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
    the external OpenID Connect (OIDC) identity provider (IdP). This mapping has the same behavior as it does when you
    create an identity provider. Only OIDC IdPs support ACR mapping. Setting AcrMapping is available in all feature
    plans. It isn't restricted to the Essentials or Plus feature plan."""


class UpdateIdentityProviderRequestDict(TypedDict):
    user_pool_id: str
    provider_name: str
    provider_details: NotRequired[dict[str, str]]
    attribute_mapping: NotRequired[dict[str, str]]
    idp_identifiers: NotRequired[list[str]]
    acr_mapping: NotRequired[dict[str, str]]
