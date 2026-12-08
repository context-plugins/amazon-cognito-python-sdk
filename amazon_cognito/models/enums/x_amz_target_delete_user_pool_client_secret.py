from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUserPoolClientSecret(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_CLIENT_SECRET = "AWSCognitoIdentityProviderService.DeleteUserPoolClientSecret"

    __str__ = str.__str__


XAmzTargetDeleteUserPoolClientSecretOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteUserPoolClientSecret | str, open_enum_validator(XAmzTargetDeleteUserPoolClientSecret)
]
