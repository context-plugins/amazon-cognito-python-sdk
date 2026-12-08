from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUserPoolSessionConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_SESSION_CONFIGURATION = "AWSCognitoIdentityProviderService.GetUserPoolSessionConfiguration"

    __str__ = str.__str__


XAmzTargetGetUserPoolSessionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetUserPoolSessionConfiguration | str, open_enum_validator(XAmzTargetGetUserPoolSessionConfiguration)
]
