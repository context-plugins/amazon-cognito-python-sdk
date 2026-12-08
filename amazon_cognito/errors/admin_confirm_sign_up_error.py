from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminConfirmSignUpErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminConfirmSignUpError:
    def map(self, status_code: int, content: bytes) -> AdminConfirmSignUpErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_confirm_sign_up_error_mapper: Final[ErrorMapper[AdminConfirmSignUpErrorBody]] = _AdminConfirmSignUpError()
