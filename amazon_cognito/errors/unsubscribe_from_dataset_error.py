from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.cognito_sync_internal_error_exception import CognitoSyncInternalErrorException
from ..models.cognito_sync_not_authorized_exception import CognitoSyncNotAuthorizedException
from ..models.cognito_sync_resource_not_found_exception import CognitoSyncResourceNotFoundException
from ..models.cognito_sync_too_many_requests_exception import CognitoSyncTooManyRequestsException
from ..models.invalid_configuration_exception import InvalidConfigurationException

UnsubscribeFromDatasetErrorBody: TypeAlias = (
    InvalidConfigurationException
    | CognitoSyncNotAuthorizedException
    | CognitoSyncResourceNotFoundException
    | CognitoSyncTooManyRequestsException
    | CognitoSyncInternalErrorException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UnsubscribeFromDatasetError:
    def map(self, status_code: int, content: bytes) -> UnsubscribeFromDatasetErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidConfigurationException](content)
            case 403:
                return decode_json[CognitoSyncNotAuthorizedException](content)
            case 404:
                return decode_json[CognitoSyncResourceNotFoundException](content)
            case 429:
                return decode_json[CognitoSyncTooManyRequestsException](content)
            case 500:
                return decode_json[CognitoSyncInternalErrorException](content)
            case _:
                return RawError(status_code, content)


unsubscribe_from_dataset_error_mapper: Final[
    ErrorMapper[UnsubscribeFromDatasetErrorBody]
] = _UnsubscribeFromDatasetError()
