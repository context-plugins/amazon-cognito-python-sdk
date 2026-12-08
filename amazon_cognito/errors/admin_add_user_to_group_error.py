from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminAddUserToGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminAddUserToGroupError:
    def map(self, status_code: int, content: bytes) -> AdminAddUserToGroupErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_add_user_to_group_error_mapper: Final[ErrorMapper[AdminAddUserToGroupErrorBody]] = _AdminAddUserToGroupError()
