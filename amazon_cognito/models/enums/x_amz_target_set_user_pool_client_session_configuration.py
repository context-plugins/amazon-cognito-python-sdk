from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUserPoolClientSessionConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_CLIENT_SESSION_CONFIGURATION = "AWSCognitoIdentityProviderService.SetUserPoolClientSessionConfiguration"

    __str__ = str.__str__


XAmzTargetSetUserPoolClientSessionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetSetUserPoolClientSessionConfiguration | str,
    open_enum_validator(XAmzTargetSetUserPoolClientSessionConfiguration),
]
