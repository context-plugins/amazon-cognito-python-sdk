from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTerms(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_TERMS = "AWSCognitoIdentityProviderService.DeleteTerms"

    __str__ = str.__str__


XAmzTargetDeleteTermsOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTerms | str, open_enum_validator(XAmzTargetDeleteTerms)
]
