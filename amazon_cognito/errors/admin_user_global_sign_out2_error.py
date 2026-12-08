from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminUserGlobalSignOut2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminUserGlobalSignOut2Error:
    def map(self, status_code: int, content: bytes) -> AdminUserGlobalSignOut2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_user_global_sign_out2_error_mapper: Final[
    ErrorMapper[AdminUserGlobalSignOut2ErrorBody]
] = _AdminUserGlobalSignOut2Error()
