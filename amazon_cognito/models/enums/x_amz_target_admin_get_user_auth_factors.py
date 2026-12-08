from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminGetUserAuthFactors(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER_AUTH_FACTORS = "AWSCognitoIdentityProviderService.AdminGetUserAuthFactors"

    __str__ = str.__str__


XAmzTargetAdminGetUserAuthFactorsOrStr: TypeAlias = Annotated[
    XAmzTargetAdminGetUserAuthFactors | str, open_enum_validator(XAmzTargetAdminGetUserAuthFactors)
]
