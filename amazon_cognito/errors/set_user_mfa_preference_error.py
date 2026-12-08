from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetUserMfaPreferenceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetUserMfaPreferenceError:
    def map(self, status_code: int, content: bytes) -> SetUserMfaPreferenceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_user_mfa_preference_error_mapper: Final[ErrorMapper[SetUserMfaPreferenceErrorBody]] = _SetUserMfaPreferenceError()
