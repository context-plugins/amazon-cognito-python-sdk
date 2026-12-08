from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GlobalSignOut2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GlobalSignOut2Error:
    def map(self, status_code: int, content: bytes) -> GlobalSignOut2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


global_sign_out2_error_mapper: Final[ErrorMapper[GlobalSignOut2ErrorBody]] = _GlobalSignOut2Error()
