from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi(str, Enum):
    """The type of issuer configuration. Determines the token issuing behavior for the user pool. ORIGINAL The original
    issuer configuration for user pools. The issuer URL is hosted in the user pool’s region and provides OIDC endpoints
    specific to that region. Original issuers have the format of https://cognito-idp.[region].amazonaws.com/[userPoolId]
    UPDATED Recommended for all user pools, including for multi-Region replication. Updated issuers host the same JWKS
    content in multiple regions, resulting in improved resilience and efficiency. Updated issuers have the format of
    https://issuer-cognito-idp"""

    ORIGINAL = "ORIGINAL"
    UPDATED = "UPDATED"

    __str__ = str.__str__


TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr: TypeAlias = Annotated[
    TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi | str,
    open_enum_validator(TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi),
]
