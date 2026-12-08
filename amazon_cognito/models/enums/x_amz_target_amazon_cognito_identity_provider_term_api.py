from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCognitoIdentityProviderTermApi(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_TERMS = "AWSCognitoIdentityProviderService.CreateTerms"

    __str__ = str.__str__


XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCognitoIdentityProviderTermApi | str,
    open_enum_validator(XAmzTargetAmazonCognitoIdentityProviderTermApi),
]
