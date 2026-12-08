from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateUserPoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateUserPoolError:
    def map(self, status_code: int, content: bytes) -> CreateUserPoolErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_user_pool_error_mapper: Final[ErrorMapper[CreateUserPoolErrorBody]] = _CreateUserPoolError()
