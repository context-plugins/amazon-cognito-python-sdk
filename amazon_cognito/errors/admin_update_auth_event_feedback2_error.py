from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminUpdateAuthEventFeedback2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminUpdateAuthEventFeedback2Error:
    def map(self, status_code: int, content: bytes) -> AdminUpdateAuthEventFeedback2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_update_auth_event_feedback2_error_mapper: Final[
    ErrorMapper[AdminUpdateAuthEventFeedback2ErrorBody]
] = _AdminUpdateAuthEventFeedback2Error()
