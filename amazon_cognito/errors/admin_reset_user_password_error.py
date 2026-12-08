from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminResetUserPasswordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminResetUserPasswordError:
    def map(self, status_code: int, content: bytes) -> AdminResetUserPasswordErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_reset_user_password_error_mapper: Final[
    ErrorMapper[AdminResetUserPasswordErrorBody]
] = _AdminResetUserPasswordError()
