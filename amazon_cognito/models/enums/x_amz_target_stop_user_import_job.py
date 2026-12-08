from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopUserImportJob(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_STOP_USER_IMPORT_JOB = "AWSCognitoIdentityProviderService.StopUserImportJob"

    __str__ = str.__str__


XAmzTargetStopUserImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetStopUserImportJob | str, open_enum_validator(XAmzTargetStopUserImportJob)
]
