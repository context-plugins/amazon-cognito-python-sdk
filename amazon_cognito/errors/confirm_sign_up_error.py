from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfirmSignUpErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfirmSignUpError:
    def map(self, status_code: int, content: bytes) -> ConfirmSignUpErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


confirm_sign_up_error_mapper: Final[ErrorMapper[ConfirmSignUpErrorBody]] = _ConfirmSignUpError()
