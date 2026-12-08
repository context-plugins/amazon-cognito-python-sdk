from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUserPoolClientSecrets(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_CLIENT_SECRETS = "AWSCognitoIdentityProviderService.ListUserPoolClientSecrets"

    __str__ = str.__str__


XAmzTargetListUserPoolClientSecretsOrStr: TypeAlias = Annotated[
    XAmzTargetListUserPoolClientSecrets | str, open_enum_validator(XAmzTargetListUserPoolClientSecrets)
]
