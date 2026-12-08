from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUserPool(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL = "AWSCognitoIdentityProviderService.CreateUserPool"

    __str__ = str.__str__


XAmzTargetCreateUserPoolOrStr: TypeAlias = Annotated[
    XAmzTargetCreateUserPool | str, open_enum_validator(XAmzTargetCreateUserPool)
]
