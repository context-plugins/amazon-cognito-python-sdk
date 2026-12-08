from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateUserPoolDomain(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_DOMAIN = "AWSCognitoIdentityProviderService.UpdateUserPoolDomain"

    __str__ = str.__str__


XAmzTargetUpdateUserPoolDomainOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateUserPoolDomain | str, open_enum_validator(XAmzTargetUpdateUserPoolDomain)
]
