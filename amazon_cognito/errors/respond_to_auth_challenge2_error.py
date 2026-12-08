from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RespondToAuthChallenge2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RespondToAuthChallenge2Error:
    def map(self, status_code: int, content: bytes) -> RespondToAuthChallenge2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


respond_to_auth_challenge2_error_mapper: Final[
    ErrorMapper[RespondToAuthChallenge2ErrorBody]
] = _RespondToAuthChallenge2Error()
