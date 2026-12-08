from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_cognito_identity_provider_amazon_cognito_identity_provider_api import (
    TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
)


class IssuerConfigurationType(SdkBaseModel):
    type_: Optional[TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr] = Field(
        default=UNSET, alias="Type"
    )
    """The type of issuer configuration. Determines the token issuing behavior for the user pool. ORIGINAL The original
    issuer configuration for user pools. The issuer URL is hosted in the user pool’s region and provides OIDC endpoints
    specific to that region. Original issuers have the format of https://cognito-idp.[region].amazonaws.com/[userPoolId]
    UPDATED Recommended for all user pools, including for multi-Region replication. Updated issuers host the same JWKS
    content in multiple regions, resulting in improved resilience and efficiency. Updated issuers have the format of
    https://issuer-cognito-idp"""


class IssuerConfigurationTypeDict(TypedDict):
    type_: NotRequired[TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr]
