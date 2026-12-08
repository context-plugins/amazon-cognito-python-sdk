from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListUserPoolReplicasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListUserPoolReplicasError:
    def map(self, status_code: int, content: bytes) -> ListUserPoolReplicasErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_user_pool_replicas_error_mapper: Final[ErrorMapper[ListUserPoolReplicasErrorBody]] = _ListUserPoolReplicasError()
