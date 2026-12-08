from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogDeliveryConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_LOG_DELIVERY_CONFIGURATION = "AWSCognitoIdentityProviderService.GetLogDeliveryConfiguration"

    __str__ = str.__str__


XAmzTargetGetLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogDeliveryConfiguration | str, open_enum_validator(XAmzTargetGetLogDeliveryConfiguration)
]
