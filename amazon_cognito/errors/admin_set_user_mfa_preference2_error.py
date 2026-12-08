from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminSetUserMfaPreference2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminSetUserMfaPreference2Error:
    def map(self, status_code: int, content: bytes) -> AdminSetUserMfaPreference2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_set_user_mfa_preference2_error_mapper: Final[
    ErrorMapper[AdminSetUserMfaPreference2ErrorBody]
] = _AdminSetUserMfaPreference2Error()
