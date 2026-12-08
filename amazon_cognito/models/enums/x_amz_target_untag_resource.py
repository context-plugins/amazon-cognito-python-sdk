from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagResource(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UNTAG_RESOURCE = "AWSCognitoIdentityProviderService.UntagResource"

    __str__ = str.__str__


XAmzTargetUntagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetUntagResource | str, open_enum_validator(XAmzTargetUntagResource)
]
