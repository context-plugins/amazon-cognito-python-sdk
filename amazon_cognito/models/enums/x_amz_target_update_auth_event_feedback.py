from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAuthEventFeedback(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_AUTH_EVENT_FEEDBACK = "AWSCognitoIdentityProviderService.UpdateAuthEventFeedback"

    __str__ = str.__str__


XAmzTargetUpdateAuthEventFeedbackOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAuthEventFeedback | str, open_enum_validator(XAmzTargetUpdateAuthEventFeedback)
]
