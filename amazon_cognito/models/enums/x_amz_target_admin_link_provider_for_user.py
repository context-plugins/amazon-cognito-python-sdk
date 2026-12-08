from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminLinkProviderForUser(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LINK_PROVIDER_FOR_USER = "AWSCognitoIdentityProviderService.AdminLinkProviderForUser"

    __str__ = str.__str__


XAmzTargetAdminLinkProviderForUserOrStr: TypeAlias = Annotated[
    XAmzTargetAdminLinkProviderForUser | str, open_enum_validator(XAmzTargetAdminLinkProviderForUser)
]
