from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminAddUserToGroup2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminAddUserToGroup2Error:
    def map(self, status_code: int, content: bytes) -> AdminAddUserToGroup2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_add_user_to_group2_error_mapper: Final[ErrorMapper[AdminAddUserToGroup2ErrorBody]] = _AdminAddUserToGroup2Error()
