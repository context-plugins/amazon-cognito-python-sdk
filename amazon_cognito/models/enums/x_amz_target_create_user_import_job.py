from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUserImportJob(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_IMPORT_JOB = "AWSCognitoIdentityProviderService.CreateUserImportJob"

    __str__ = str.__str__


XAmzTargetCreateUserImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetCreateUserImportJob | str, open_enum_validator(XAmzTargetCreateUserImportJob)
]
