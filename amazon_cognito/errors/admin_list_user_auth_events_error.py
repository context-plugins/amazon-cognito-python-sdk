from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminListUserAuthEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminListUserAuthEventsError:
    def map(self, status_code: int, content: bytes) -> AdminListUserAuthEventsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_list_user_auth_events_error_mapper: Final[
    ErrorMapper[AdminListUserAuthEventsErrorBody]
] = _AdminListUserAuthEventsError()
