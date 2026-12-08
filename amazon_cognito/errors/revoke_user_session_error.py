from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RevokeUserSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RevokeUserSessionError:
    def map(self, status_code: int, content: bytes) -> RevokeUserSessionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


revoke_user_session_error_mapper: Final[ErrorMapper[RevokeUserSessionErrorBody]] = _RevokeUserSessionError()
