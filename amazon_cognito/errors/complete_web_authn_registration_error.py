from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompleteWebAuthnRegistrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompleteWebAuthnRegistrationError:
    def map(self, status_code: int, content: bytes) -> CompleteWebAuthnRegistrationErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


complete_web_authn_registration_error_mapper: Final[
    ErrorMapper[CompleteWebAuthnRegistrationErrorBody]
] = _CompleteWebAuthnRegistrationError()
