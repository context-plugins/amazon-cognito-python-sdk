from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProvisionedLimit(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_PROVISIONED_LIMIT = "AWSCognitoIdentityProviderService.GetProvisionedLimit"

    __str__ = str.__str__


XAmzTargetGetProvisionedLimitOrStr: TypeAlias = Annotated[
    XAmzTargetGetProvisionedLimit | str, open_enum_validator(XAmzTargetGetProvisionedLimit)
]
