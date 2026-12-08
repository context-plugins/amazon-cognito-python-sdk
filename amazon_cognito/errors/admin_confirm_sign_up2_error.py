from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminConfirmSignUp2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminConfirmSignUp2Error:
    def map(self, status_code: int, content: bytes) -> AdminConfirmSignUp2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_confirm_sign_up2_error_mapper: Final[ErrorMapper[AdminConfirmSignUp2ErrorBody]] = _AdminConfirmSignUp2Error()
