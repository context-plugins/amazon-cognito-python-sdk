from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAdminSetUserMfaPreference(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_MFA_PREFERENCE = "AWSCognitoIdentityProviderService.AdminSetUserMFAPreference"

    __str__ = str.__str__


XAmzTargetAdminSetUserMfaPreferenceOrStr: TypeAlias = Annotated[
    XAmzTargetAdminSetUserMfaPreference | str, open_enum_validator(XAmzTargetAdminSetUserMfaPreference)
]
