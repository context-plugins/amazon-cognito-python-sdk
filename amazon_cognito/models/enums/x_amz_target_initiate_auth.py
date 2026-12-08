from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInitiateAuth(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_INITIATE_AUTH = "AWSCognitoIdentityProviderService.InitiateAuth"

    __str__ = str.__str__


XAmzTargetInitiateAuthOrStr: TypeAlias = Annotated[
    XAmzTargetInitiateAuth | str, open_enum_validator(XAmzTargetInitiateAuth)
]
