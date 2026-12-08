from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminRespondToAuthChallenge2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminRespondToAuthChallenge2Error:
    def map(self, status_code: int, content: bytes) -> AdminRespondToAuthChallenge2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_respond_to_auth_challenge2_error_mapper: Final[
    ErrorMapper[AdminRespondToAuthChallenge2ErrorBody]
] = _AdminRespondToAuthChallenge2Error()
