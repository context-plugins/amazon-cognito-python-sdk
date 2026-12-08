from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminInitiateAuth2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminInitiateAuth2Error:
    def map(self, status_code: int, content: bytes) -> AdminInitiateAuth2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_initiate_auth2_error_mapper: Final[ErrorMapper[AdminInitiateAuth2ErrorBody]] = _AdminInitiateAuth2Error()
