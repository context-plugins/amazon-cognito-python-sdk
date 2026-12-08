from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ForgotPasswordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ForgotPasswordError:
    def map(self, status_code: int, content: bytes) -> ForgotPasswordErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


forgot_password_error_mapper: Final[ErrorMapper[ForgotPasswordErrorBody]] = _ForgotPasswordError()
