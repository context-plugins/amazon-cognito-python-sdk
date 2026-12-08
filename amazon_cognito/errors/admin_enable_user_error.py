from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminEnableUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminEnableUserError:
    def map(self, status_code: int, content: bytes) -> AdminEnableUserErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_enable_user_error_mapper: Final[ErrorMapper[AdminEnableUserErrorBody]] = _AdminEnableUserError()
