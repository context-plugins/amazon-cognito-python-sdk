from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOpenIdTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOpenIdTokenError:
    def map(self, status_code: int, content: bytes) -> GetOpenIdTokenErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_open_id_token_error_mapper: Final[ErrorMapper[GetOpenIdTokenErrorBody]] = _GetOpenIdTokenError()
