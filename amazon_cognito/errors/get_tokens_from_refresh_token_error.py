from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTokensFromRefreshTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTokensFromRefreshTokenError:
    def map(self, status_code: int, content: bytes) -> GetTokensFromRefreshTokenErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_tokens_from_refresh_token_error_mapper: Final[
    ErrorMapper[GetTokensFromRefreshTokenErrorBody]
] = _GetTokensFromRefreshTokenError()
