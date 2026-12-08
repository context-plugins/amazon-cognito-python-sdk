from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUserPoolClient(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_CLIENT = "AWSCognitoIdentityProviderService.DeleteUserPoolClient"

    __str__ = str.__str__


XAmzTargetDeleteUserPoolClientOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteUserPoolClient | str, open_enum_validator(XAmzTargetDeleteUserPoolClient)
]
