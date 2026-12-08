from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER = "AWSCognitoIdentityProviderService.DeleteUser"

    __str__ = str.__str__


XAmzTargetDeleteUserOrStr: TypeAlias = Annotated[XAmzTargetDeleteUser | str, open_enum_validator(XAmzTargetDeleteUser)]
