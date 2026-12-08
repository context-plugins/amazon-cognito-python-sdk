from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminUpdateAuthEventFeedback(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_AUTH_EVENT_FEEDBACK = "AWSCognitoIdentityProviderService.AdminUpdateAuthEventFeedback"

    __str__ = str.__str__


XAmzTargetAdminUpdateAuthEventFeedbackOrStr: TypeAlias = Annotated[
    XAmzTargetAdminUpdateAuthEventFeedback | str, open_enum_validator(XAmzTargetAdminUpdateAuthEventFeedback)
]
