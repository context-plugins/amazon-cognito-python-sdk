from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.cognito_sync_concurrent_modification_exception import CognitoSyncConcurrentModificationException
from ..models.cognito_sync_internal_error_exception import CognitoSyncInternalErrorException
from ..models.cognito_sync_not_authorized_exception import CognitoSyncNotAuthorizedException
from ..models.cognito_sync_resource_not_found_exception import CognitoSyncResourceNotFoundException
from ..models.cognito_sync_too_many_requests_exception import CognitoSyncTooManyRequestsException

SetIdentityPoolConfigurationErrorBody: TypeAlias = (
    CognitoSyncConcurrentModificationException
    | CognitoSyncNotAuthorizedException
    | CognitoSyncResourceNotFoundException
    | CognitoSyncTooManyRequestsException
    | CognitoSyncInternalErrorException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SetIdentityPoolConfigurationError:
    def map(self, status_code: int, content: bytes) -> SetIdentityPoolConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[CognitoSyncConcurrentModificationException](content)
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


set_identity_pool_configuration_error_mapper: Final[
    ErrorMapper[SetIdentityPoolConfigurationErrorBody]
] = _SetIdentityPoolConfigurationError()
