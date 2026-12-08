from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminDeleteUser2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminDeleteUser2Error:
    def map(self, status_code: int, content: bytes) -> AdminDeleteUser2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_delete_user2_error_mapper: Final[ErrorMapper[AdminDeleteUser2ErrorBody]] = _AdminDeleteUser2Error()
