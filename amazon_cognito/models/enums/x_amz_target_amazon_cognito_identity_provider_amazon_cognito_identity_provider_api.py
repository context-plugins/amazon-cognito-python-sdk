from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADD_CUSTOM_ATTRIBUTES = "AWSCognitoIdentityProviderService.AddCustomAttributes"

    __str__ = str.__str__


XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi | str,
    open_enum_validator(XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi),
]
