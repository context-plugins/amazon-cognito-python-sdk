from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminGetDevice(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_DEVICE = "AWSCognitoIdentityProviderService.AdminGetDevice"

    __str__ = str.__str__


XAmzTargetAdminGetDeviceOrStr: TypeAlias = Annotated[
    XAmzTargetAdminGetDevice | str, open_enum_validator(XAmzTargetAdminGetDevice)
]
