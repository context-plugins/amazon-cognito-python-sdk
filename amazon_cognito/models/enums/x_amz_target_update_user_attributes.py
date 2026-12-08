from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateUserAttributes(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_ATTRIBUTES = "AWSCognitoIdentityProviderService.UpdateUserAttributes"

    __str__ = str.__str__


XAmzTargetUpdateUserAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateUserAttributes | str, open_enum_validator(XAmzTargetUpdateUserAttributes)
]
