from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminInitiateAuthErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminInitiateAuthError:
    def map(self, status_code: int, content: bytes) -> AdminInitiateAuthErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_initiate_auth_error_mapper: Final[ErrorMapper[AdminInitiateAuthErrorBody]] = _AdminInitiateAuthError()
