from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.cognito_sync_internal_error_exception import CognitoSyncInternalErrorException
from ..models.cognito_sync_invalid_parameter_exception import CognitoSyncInvalidParameterException
from ..models.cognito_sync_not_authorized_exception import CognitoSyncNotAuthorizedException
from ..models.cognito_sync_resource_not_found_exception import CognitoSyncResourceNotFoundException

GetBulkPublishDetailsErrorBody: TypeAlias = (
    CognitoSyncInvalidParameterException
    | CognitoSyncNotAuthorizedException
    | CognitoSyncResourceNotFoundException
    | CognitoSyncInternalErrorException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetBulkPublishDetailsError:
    def map(self, status_code: int, content: bytes) -> GetBulkPublishDetailsErrorBody:
        match status_code:
            case 400:
                return decode_json[CognitoSyncInvalidParameterException](content)
            case 403:
                return decode_json[CognitoSyncNotAuthorizedException](content)
            case 404:
                return decode_json[CognitoSyncResourceNotFoundException](content)
            case 500:
                return decode_json[CognitoSyncInternalErrorException](content)
            case _:
                return RawError(status_code, content)


get_bulk_publish_details_error_mapper: Final[
    ErrorMapper[GetBulkPublishDetailsErrorBody]
] = _GetBulkPublishDetailsError()
