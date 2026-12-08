from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminResetUserPassword2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminResetUserPassword2Error:
    def map(self, status_code: int, content: bytes) -> AdminResetUserPassword2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_reset_user_password2_error_mapper: Final[
    ErrorMapper[AdminResetUserPassword2ErrorBody]
] = _AdminResetUserPassword2Error()
