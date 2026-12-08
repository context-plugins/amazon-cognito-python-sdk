from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RespondToAuthChallengeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RespondToAuthChallengeError:
    def map(self, status_code: int, content: bytes) -> RespondToAuthChallengeErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


respond_to_auth_challenge_error_mapper: Final[
    ErrorMapper[RespondToAuthChallengeErrorBody]
] = _RespondToAuthChallengeError()
