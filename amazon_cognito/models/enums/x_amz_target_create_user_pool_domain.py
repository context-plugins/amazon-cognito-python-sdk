from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUserPoolDomain(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_DOMAIN = "AWSCognitoIdentityProviderService.CreateUserPoolDomain"

    __str__ = str.__str__


XAmzTargetCreateUserPoolDomainOrStr: TypeAlias = Annotated[
    XAmzTargetCreateUserPoolDomain | str, open_enum_validator(XAmzTargetCreateUserPoolDomain)
]
