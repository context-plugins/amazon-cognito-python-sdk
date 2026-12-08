from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateIdentityProvider(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_IDENTITY_PROVIDER = "AWSCognitoIdentityProviderService.UpdateIdentityProvider"

    __str__ = str.__str__


XAmzTargetUpdateIdentityProviderOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateIdentityProvider | str, open_enum_validator(XAmzTargetUpdateIdentityProvider)
]
