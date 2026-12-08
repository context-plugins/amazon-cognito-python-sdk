from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUserMfaPreference(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_MFA_PREFERENCE = "AWSCognitoIdentityProviderService.SetUserMFAPreference"

    __str__ = str.__str__


XAmzTargetSetUserMfaPreferenceOrStr: TypeAlias = Annotated[
    XAmzTargetSetUserMfaPreference | str, open_enum_validator(XAmzTargetSetUserMfaPreference)
]
