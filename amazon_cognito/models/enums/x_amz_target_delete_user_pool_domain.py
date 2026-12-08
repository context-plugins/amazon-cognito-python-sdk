from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUserPoolDomain(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_DOMAIN = "AWSCognitoIdentityProviderService.DeleteUserPoolDomain"

    __str__ = str.__str__


XAmzTargetDeleteUserPoolDomainOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteUserPoolDomain | str, open_enum_validator(XAmzTargetDeleteUserPoolDomain)
]
