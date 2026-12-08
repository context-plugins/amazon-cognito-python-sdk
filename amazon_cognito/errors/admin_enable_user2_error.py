from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminEnableUser2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminEnableUser2Error:
    def map(self, status_code: int, content: bytes) -> AdminEnableUser2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_enable_user2_error_mapper: Final[ErrorMapper[AdminEnableUser2ErrorBody]] = _AdminEnableUser2Error()
