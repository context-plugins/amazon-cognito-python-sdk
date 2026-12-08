from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateSoftwareToken(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ASSOCIATE_SOFTWARE_TOKEN = "AWSCognitoIdentityProviderService.AssociateSoftwareToken"

    __str__ = str.__str__


XAmzTargetAssociateSoftwareTokenOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateSoftwareToken | str, open_enum_validator(XAmzTargetAssociateSoftwareToken)
]
