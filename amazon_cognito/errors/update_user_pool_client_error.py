from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateUserPoolClientErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateUserPoolClientError:
    def map(self, status_code: int, content: bytes) -> UpdateUserPoolClientErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_user_pool_client_error_mapper: Final[ErrorMapper[UpdateUserPoolClientErrorBody]] = _UpdateUserPoolClientError()
