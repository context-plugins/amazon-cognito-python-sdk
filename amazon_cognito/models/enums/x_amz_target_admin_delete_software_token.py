from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminDeleteSoftwareToken(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_SOFTWARE_TOKEN = "AWSCognitoIdentityProviderService.AdminDeleteSoftwareToken"

    __str__ = str.__str__


XAmzTargetAdminDeleteSoftwareTokenOrStr: TypeAlias = Annotated[
    XAmzTargetAdminDeleteSoftwareToken | str, open_enum_validator(XAmzTargetAdminDeleteSoftwareToken)
]
