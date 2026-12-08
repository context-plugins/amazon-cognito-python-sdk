from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUserPoolClient(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_CLIENT = "AWSCognitoIdentityProviderService.CreateUserPoolClient"

    __str__ = str.__str__


XAmzTargetCreateUserPoolClientOrStr: TypeAlias = Annotated[
    XAmzTargetCreateUserPoolClient | str, open_enum_validator(XAmzTargetCreateUserPoolClient)
]
