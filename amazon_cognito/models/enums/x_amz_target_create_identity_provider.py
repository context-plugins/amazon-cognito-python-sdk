from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateIdentityProvider(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_IDENTITY_PROVIDER = "AWSCognitoIdentityProviderService.CreateIdentityProvider"

    __str__ = str.__str__


XAmzTargetCreateIdentityProviderOrStr: TypeAlias = Annotated[
    XAmzTargetCreateIdentityProvider | str, open_enum_validator(XAmzTargetCreateIdentityProvider)
]
