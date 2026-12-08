from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListUserPoolsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListUserPoolsError:
    def map(self, status_code: int, content: bytes) -> ListUserPoolsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_user_pools_error_mapper: Final[ErrorMapper[ListUserPoolsErrorBody]] = _ListUserPoolsError()
