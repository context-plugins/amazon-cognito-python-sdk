from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminInitiateAuth(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_INITIATE_AUTH = "AWSCognitoIdentityProviderService.AdminInitiateAuth"

    __str__ = str.__str__


XAmzTargetAdminInitiateAuthOrStr: TypeAlias = Annotated[
    XAmzTargetAdminInitiateAuth | str, open_enum_validator(XAmzTargetAdminInitiateAuth)
]
