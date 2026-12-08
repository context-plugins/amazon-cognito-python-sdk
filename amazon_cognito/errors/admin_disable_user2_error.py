from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminDisableUser2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminDisableUser2Error:
    def map(self, status_code: int, content: bytes) -> AdminDisableUser2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_disable_user2_error_mapper: Final[ErrorMapper[AdminDisableUser2ErrorBody]] = _AdminDisableUser2Error()
