from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminRespondToAuthChallenge(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESPOND_TO_AUTH_CHALLENGE = "AWSCognitoIdentityProviderService.AdminRespondToAuthChallenge"

    __str__ = str.__str__


XAmzTargetAdminRespondToAuthChallengeOrStr: TypeAlias = Annotated[
    XAmzTargetAdminRespondToAuthChallenge | str, open_enum_validator(XAmzTargetAdminRespondToAuthChallenge)
]
