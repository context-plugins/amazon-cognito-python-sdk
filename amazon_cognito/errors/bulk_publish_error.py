from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.already_streamed_exception import AlreadyStreamedException
from ..models.cognito_sync_internal_error_exception import CognitoSyncInternalErrorException
from ..models.cognito_sync_not_authorized_exception import CognitoSyncNotAuthorizedException
from ..models.cognito_sync_resource_not_found_exception import CognitoSyncResourceNotFoundException

BulkPublishErrorBody: TypeAlias = (
    AlreadyStreamedException
    | CognitoSyncNotAuthorizedException
    | CognitoSyncResourceNotFoundException
    | CognitoSyncInternalErrorException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _BulkPublishError:
    def map(self, status_code: int, content: bytes) -> BulkPublishErrorBody:
        match status_code:
            case 400:
                return decode_json[AlreadyStreamedException](content)
            case 403:
                return decode_json[CognitoSyncNotAuthorizedException](content)
            case 404:
                return decode_json[CognitoSyncResourceNotFoundException](content)
            case 500:
                return decode_json[CognitoSyncInternalErrorException](content)
            case _:
                return RawError(status_code, content)


bulk_publish_error_mapper: Final[ErrorMapper[BulkPublishErrorBody]] = _BulkPublishError()
