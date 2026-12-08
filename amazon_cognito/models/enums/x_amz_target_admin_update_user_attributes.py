from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminUpdateUserAttributes(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_USER_ATTRIBUTES = "AWSCognitoIdentityProviderService.AdminUpdateUserAttributes"

    __str__ = str.__str__


XAmzTargetAdminUpdateUserAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetAdminUpdateUserAttributes | str, open_enum_validator(XAmzTargetAdminUpdateUserAttributes)
]
