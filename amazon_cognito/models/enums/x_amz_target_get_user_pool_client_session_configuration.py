from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUserPoolClientSessionConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_CLIENT_SESSION_CONFIGURATION = "AWSCognitoIdentityProviderService.GetUserPoolClientSessionConfiguration"

    __str__ = str.__str__


XAmzTargetGetUserPoolClientSessionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetUserPoolClientSessionConfiguration | str,
    open_enum_validator(XAmzTargetGetUserPoolClientSessionConfiguration),
]
