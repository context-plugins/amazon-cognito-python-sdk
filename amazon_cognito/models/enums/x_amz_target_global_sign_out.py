from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGlobalSignOut(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GLOBAL_SIGN_OUT = "AWSCognitoIdentityProviderService.GlobalSignOut"

    __str__ = str.__str__


XAmzTargetGlobalSignOutOrStr: TypeAlias = Annotated[
    XAmzTargetGlobalSignOut | str, open_enum_validator(XAmzTargetGlobalSignOut)
]
