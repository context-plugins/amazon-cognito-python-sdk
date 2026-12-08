from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIdentityProviderByIdentifier(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_IDENTITY_PROVIDER_BY_IDENTIFIER = "AWSCognitoIdentityProviderService.GetIdentityProviderByIdentifier"

    __str__ = str.__str__


XAmzTargetGetIdentityProviderByIdentifierOrStr: TypeAlias = Annotated[
    XAmzTargetGetIdentityProviderByIdentifier | str, open_enum_validator(XAmzTargetGetIdentityProviderByIdentifier)
]
