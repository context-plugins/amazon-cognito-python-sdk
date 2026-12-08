from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartUserImportJob(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_START_USER_IMPORT_JOB = "AWSCognitoIdentityProviderService.StartUserImportJob"

    __str__ = str.__str__


XAmzTargetStartUserImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartUserImportJob | str, open_enum_validator(XAmzTargetStartUserImportJob)
]
