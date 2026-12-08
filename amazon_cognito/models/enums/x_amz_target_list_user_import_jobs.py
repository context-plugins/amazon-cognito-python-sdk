from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUserImportJobs(str, Enum):
    AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_IMPORT_JOBS = "AWSCognitoIdentityProviderService.ListUserImportJobs"

    __str__ = str.__str__


XAmzTargetListUserImportJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListUserImportJobs | str, open_enum_validator(XAmzTargetListUserImportJobs)
]
