from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUserAuthFactors(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_AUTH_FACTORS = "AWSCognitoIdentityProviderService.GetUserAuthFactors"

    __str__ = str.__str__


XAmzTargetGetUserAuthFactorsOrStr: TypeAlias = Annotated[
    XAmzTargetGetUserAuthFactors | str, open_enum_validator(XAmzTargetGetUserAuthFactors)
]
