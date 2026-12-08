from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateIdentityPoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateIdentityPoolError:
    def map(self, status_code: int, content: bytes) -> CreateIdentityPoolErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_identity_pool_error_mapper: Final[ErrorMapper[CreateIdentityPoolErrorBody]] = _CreateIdentityPoolError()
