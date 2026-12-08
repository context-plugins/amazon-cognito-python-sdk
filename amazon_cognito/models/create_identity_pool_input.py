from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cognito_identity_provider import CognitoIdentityProvider, CognitoIdentityProviderDict


class CreateIdentityPoolInput(SdkBaseModel):
    identity_pool_name: str = Field(alias="IdentityPoolName")
    """A string that you provide."""

    allow_unauthenticated_identities: bool = Field(alias="AllowUnauthenticatedIdentities")
    """TRUE if the identity pool supports unauthenticated logins."""

    allow_classic_flow: Optional[bool] = Field(default=UNSET, alias="AllowClassicFlow")
    """Enables or disables the Basic (Classic) authentication flow. For more information, see Identity Pools (Federated
    Identities) Authentication Flow in the Amazon Cognito Developer Guide."""

    supported_login_providers: Optional[dict[str, str]] = Field(default=UNSET, alias="SupportedLoginProviders")
    """Optional key:value pairs mapping provider names to provider app IDs."""

    developer_provider_name: Optional[str] = Field(default=UNSET, alias="DeveloperProviderName")
    """The "domain" by which Cognito will refer to your users. This name acts as a placeholder that allows your backend
    and the Cognito service to communicate about the developer provider. For the DeveloperProviderName, you can use
    letters as well as period (.), underscore (_), and dash (-). Once you have set a developer provider name, you cannot
    change it. Please take care in setting this parameter."""

    open_id_connect_provider_arns: Optional[list[str]] = Field(default=UNSET, alias="OpenIdConnectProviderARNs")
    """The Amazon Resource Names (ARN) of the OpenID Connect providers."""

    cognito_identity_providers: Optional[list[CognitoIdentityProvider]] = Field(
        default=UNSET, alias="CognitoIdentityProviders"
    )
    """An array of Amazon Cognito user pools and their client IDs."""

    saml_provider_arns: Optional[list[str]] = Field(default=UNSET, alias="SamlProviderARNs")
    """An array of Amazon Resource Names (ARNs) of the SAML provider for your identity pool."""

    identity_pool_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="IdentityPoolTags")
    """Tags to assign to the identity pool. A tag is a label that you can apply to identity pools to categorize and
    manage them in different ways, such as by purpose, owner, environment, or other criteria."""


class CreateIdentityPoolInputDict(TypedDict):
    identity_pool_name: str
    allow_unauthenticated_identities: bool
    allow_classic_flow: NotRequired[bool]
    supported_login_providers: NotRequired[dict[str, str]]
    developer_provider_name: NotRequired[str]
    open_id_connect_provider_arns: NotRequired[list[str]]
    cognito_identity_providers: NotRequired[list[CognitoIdentityProviderDict]]
    saml_provider_arns: NotRequired[list[str]]
    identity_pool_tags: NotRequired[dict[str, str]]
