from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUserPool(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL = "AWSCognitoIdentityProviderService.DeleteUserPool"

    __str__ = str.__str__


XAmzTargetDeleteUserPoolOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteUserPool | str, open_enum_validator(XAmzTargetDeleteUserPool)
]
