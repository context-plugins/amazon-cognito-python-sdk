from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAuthEventFeedbackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAuthEventFeedbackError:
    def map(self, status_code: int, content: bytes) -> UpdateAuthEventFeedbackErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_auth_event_feedback_error_mapper: Final[
    ErrorMapper[UpdateAuthEventFeedbackErrorBody]
] = _UpdateAuthEventFeedbackError()
