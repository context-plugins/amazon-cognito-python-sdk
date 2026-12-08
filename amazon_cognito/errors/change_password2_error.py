from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ChangePassword2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ChangePassword2Error:
    def map(self, status_code: int, content: bytes) -> ChangePassword2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


change_password2_error_mapper: Final[ErrorMapper[ChangePassword2ErrorBody]] = _ChangePassword2Error()
