from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRespondToAuthChallenge(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESPOND_TO_AUTH_CHALLENGE = "AWSCognitoIdentityProviderService.RespondToAuthChallenge"

    __str__ = str.__str__


XAmzTargetRespondToAuthChallengeOrStr: TypeAlias = Annotated[
    XAmzTargetRespondToAuthChallenge | str, open_enum_validator(XAmzTargetRespondToAuthChallenge)
]
