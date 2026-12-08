from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminListUserSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminListUserSessionsError:
    def map(self, status_code: int, content: bytes) -> AdminListUserSessionsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_list_user_sessions_error_mapper: Final[
    ErrorMapper[AdminListUserSessionsErrorBody]
] = _AdminListUserSessionsError()
