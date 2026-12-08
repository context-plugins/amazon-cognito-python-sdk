from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SignUpErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SignUpError:
    def map(self, status_code: int, content: bytes) -> SignUpErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sign_up_error_mapper: Final[ErrorMapper[SignUpErrorBody]] = _SignUpError()
