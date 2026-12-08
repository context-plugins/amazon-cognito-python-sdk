from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyUserAttribute2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyUserAttribute2Error:
    def map(self, status_code: int, content: bytes) -> VerifyUserAttribute2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_user_attribute2_error_mapper: Final[ErrorMapper[VerifyUserAttribute2ErrorBody]] = _VerifyUserAttribute2Error()
