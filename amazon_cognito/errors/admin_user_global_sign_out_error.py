from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminUserGlobalSignOutErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminUserGlobalSignOutError:
    def map(self, status_code: int, content: bytes) -> AdminUserGlobalSignOutErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_user_global_sign_out_error_mapper: Final[
    ErrorMapper[AdminUserGlobalSignOutErrorBody]
] = _AdminUserGlobalSignOutError()
