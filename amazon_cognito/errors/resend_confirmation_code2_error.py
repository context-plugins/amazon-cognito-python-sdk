from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResendConfirmationCode2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResendConfirmationCode2Error:
    def map(self, status_code: int, content: bytes) -> ResendConfirmationCode2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


resend_confirmation_code2_error_mapper: Final[
    ErrorMapper[ResendConfirmationCode2ErrorBody]
] = _ResendConfirmationCode2Error()
