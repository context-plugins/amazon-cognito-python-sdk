from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminDeleteUserAttributes(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER_ATTRIBUTES = "AWSCognitoIdentityProviderService.AdminDeleteUserAttributes"

    __str__ = str.__str__


XAmzTargetAdminDeleteUserAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetAdminDeleteUserAttributes | str, open_enum_validator(XAmzTargetAdminDeleteUserAttributes)
]
