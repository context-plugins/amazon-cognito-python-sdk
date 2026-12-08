from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDevices(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_DEVICES = "AWSCognitoIdentityProviderService.ListDevices"

    __str__ = str.__str__


XAmzTargetListDevicesOrStr: TypeAlias = Annotated[
    XAmzTargetListDevices | str, open_enum_validator(XAmzTargetListDevices)
]
