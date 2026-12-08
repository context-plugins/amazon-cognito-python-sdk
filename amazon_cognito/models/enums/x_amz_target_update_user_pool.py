from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateUserPool(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL = "AWSCognitoIdentityProviderService.UpdateUserPool"

    __str__ = str.__str__


XAmzTargetUpdateUserPoolOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateUserPool | str, open_enum_validator(XAmzTargetUpdateUserPool)
]
