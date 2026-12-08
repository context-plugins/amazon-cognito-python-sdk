from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADD_USER_POOL_CLIENT_SECRET = "AWSCognitoIdentityProviderService.AddUserPoolClientSecret"

    __str__ = str.__str__


XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi | str,
    open_enum_validator(XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi),
]
