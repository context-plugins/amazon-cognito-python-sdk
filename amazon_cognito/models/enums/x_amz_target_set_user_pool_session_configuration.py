from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUserPoolSessionConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_SESSION_CONFIGURATION = "AWSCognitoIdentityProviderService.SetUserPoolSessionConfiguration"

    __str__ = str.__str__


XAmzTargetSetUserPoolSessionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetSetUserPoolSessionConfiguration | str, open_enum_validator(XAmzTargetSetUserPoolSessionConfiguration)
]
