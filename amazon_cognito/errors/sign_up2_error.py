from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SignUp2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SignUp2Error:
    def map(self, status_code: int, content: bytes) -> SignUp2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sign_up2_error_mapper: Final[ErrorMapper[SignUp2ErrorBody]] = _SignUp2Error()
