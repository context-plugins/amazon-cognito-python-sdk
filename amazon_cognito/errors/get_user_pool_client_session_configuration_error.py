from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetUserPoolClientSessionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetUserPoolClientSessionConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetUserPoolClientSessionConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_user_pool_client_session_configuration_error_mapper: Final[
    ErrorMapper[GetUserPoolClientSessionConfigurationErrorBody]
] = _GetUserPoolClientSessionConfigurationError()
