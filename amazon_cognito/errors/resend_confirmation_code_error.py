from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResendConfirmationCodeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResendConfirmationCodeError:
    def map(self, status_code: int, content: bytes) -> ResendConfirmationCodeErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


resend_confirmation_code_error_mapper: Final[
    ErrorMapper[ResendConfirmationCodeErrorBody]
] = _ResendConfirmationCodeError()
