from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminDisableUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminDisableUserError:
    def map(self, status_code: int, content: bytes) -> AdminDisableUserErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_disable_user_error_mapper: Final[ErrorMapper[AdminDisableUserErrorBody]] = _AdminDisableUserError()
