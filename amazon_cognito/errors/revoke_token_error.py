from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RevokeTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RevokeTokenError:
    def map(self, status_code: int, content: bytes) -> RevokeTokenErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


revoke_token_error_mapper: Final[ErrorMapper[RevokeTokenErrorBody]] = _RevokeTokenError()
