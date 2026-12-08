from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

InitiateAuthErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _InitiateAuthError:
    def map(self, status_code: int, content: bytes) -> InitiateAuthErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


initiate_auth_error_mapper: Final[ErrorMapper[InitiateAuthErrorBody]] = _InitiateAuthError()
