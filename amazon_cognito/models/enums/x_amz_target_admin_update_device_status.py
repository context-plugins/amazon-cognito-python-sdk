from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminUpdateDeviceStatus(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_DEVICE_STATUS = "AWSCognitoIdentityProviderService.AdminUpdateDeviceStatus"

    __str__ = str.__str__


XAmzTargetAdminUpdateDeviceStatusOrStr: TypeAlias = Annotated[
    XAmzTargetAdminUpdateDeviceStatus | str, open_enum_validator(XAmzTargetAdminUpdateDeviceStatus)
]
