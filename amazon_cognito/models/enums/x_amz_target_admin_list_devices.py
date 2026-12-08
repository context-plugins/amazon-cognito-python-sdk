from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminListDevices(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_DEVICES = "AWSCognitoIdentityProviderService.AdminListDevices"

    __str__ = str.__str__


XAmzTargetAdminListDevicesOrStr: TypeAlias = Annotated[
    XAmzTargetAdminListDevices | str, open_enum_validator(XAmzTargetAdminListDevices)
]
