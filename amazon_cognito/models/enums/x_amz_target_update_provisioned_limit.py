from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProvisionedLimit(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_PROVISIONED_LIMIT = "AWSCognitoIdentityProviderService.UpdateProvisionedLimit"

    __str__ = str.__str__


XAmzTargetUpdateProvisionedLimitOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProvisionedLimit | str, open_enum_validator(XAmzTargetUpdateProvisionedLimit)
]
