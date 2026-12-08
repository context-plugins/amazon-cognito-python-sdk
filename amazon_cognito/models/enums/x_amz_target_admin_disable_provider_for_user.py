from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminDisableProviderForUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_PROVIDER_FOR_USER = "AWSCognitoIdentityProviderService.AdminDisableProviderForUser"

    __str__ = str.__str__


XAmzTargetAdminDisableProviderForUserOrStr: TypeAlias = Annotated[
    XAmzTargetAdminDisableProviderForUser | str, open_enum_validator(XAmzTargetAdminDisableProviderForUser)
]
