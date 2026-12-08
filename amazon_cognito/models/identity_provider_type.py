from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.provider_type_identity_provider_type import ProviderTypeIdentityProviderTypeOrStr


class IdentityProviderType(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool associated with the IdP."""

    provider_name: Optional[str] = Field(default=UNSET, alias="ProviderName")
    """A friendly name for the IdP."""

    provider_type: Optional[ProviderTypeIdentityProviderTypeOrStr] = Field(default=UNSET, alias="ProviderType")
    """The type of IdP. Either SAML, OIDC, or a named social identity provider."""

    provider_details: Optional[dict[str, str]] = Field(default=UNSET, alias="ProviderDetails")
    """The scopes, URLs, and identifiers for your external identity provider. The following examples describe the
    provider detail keys for each IdP type. These values and their schema are subject to change. Social IdP
    authorize_scopes values must match the values listed here. OpenID Connect (OIDC) Amazon Cognito accepts the
    following elements when it can't discover endpoint URLs from oidc_issuer: attributes_url, authorize_url, jwks_uri,
    token_url. Create or update request: "ProviderDetails": { "attributes_request_method": "GET", "attributes_url":
    "https://auth.example.com/userInfo", "authorize_scopes"""

    attribute_mapping: Optional[dict[str, str]] = Field(default=UNSET, alias="AttributeMapping")
    """A mapping of IdP attributes to standard and custom user pool attributes."""

    idp_identifiers: Optional[list[str]] = Field(default=UNSET, alias="IdpIdentifiers")
    """A list of IdP identifiers. IdP identifiers are strings that represent friendly names or domain names of IdPs, for
    example MyIdP or auth.example.com. You can choose to route user authorization requests to the right IdP with either
    IdP identifiers or IdP names. For more information, see identity_provider and idp_identifier at Authorize
    endpoint."""

    acr_mapping: Optional[dict[str, str]] = Field(default=UNSET, alias="AcrMapping")
    """A mapping between the authentication context class reference (ACR) levels of your user pool and the ACR values of
    the external OpenID Connect (OIDC) identity provider (IdP), so that your application gets a consistent step-up
    experience regardless of which IdP authenticated the user. The map is keyed by level, from Level1 through Level4."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class IdentityProviderTypeDict(TypedDict):
    user_pool_id: NotRequired[str]
    provider_name: NotRequired[str]
    provider_type: NotRequired[ProviderTypeIdentityProviderTypeOrStr]
    provider_details: NotRequired[dict[str, str]]
    attribute_mapping: NotRequired[dict[str, str]]
    idp_identifiers: NotRequired[list[str]]
    acr_mapping: NotRequired[dict[str, str]]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
