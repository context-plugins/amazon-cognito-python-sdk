from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminCreateUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminCreateUserError:
    def map(self, status_code: int, content: bytes) -> AdminCreateUserErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_create_user_error_mapper: Final[ErrorMapper[AdminCreateUserErrorBody]] = _AdminCreateUserError()
