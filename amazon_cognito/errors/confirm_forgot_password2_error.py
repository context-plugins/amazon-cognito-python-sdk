from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfirmForgotPassword2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfirmForgotPassword2Error:
    def map(self, status_code: int, content: bytes) -> ConfirmForgotPassword2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


confirm_forgot_password2_error_mapper: Final[
    ErrorMapper[ConfirmForgotPassword2ErrorBody]
] = _ConfirmForgotPassword2Error()
