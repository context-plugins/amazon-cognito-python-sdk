from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetLogDeliveryConfiguration(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_LOG_DELIVERY_CONFIGURATION = "AWSCognitoIdentityProviderService.SetLogDeliveryConfiguration"

    __str__ = str.__str__


XAmzTargetSetLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetSetLogDeliveryConfiguration | str, open_enum_validator(XAmzTargetSetLogDeliveryConfiguration)
]
