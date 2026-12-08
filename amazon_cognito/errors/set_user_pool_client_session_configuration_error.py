from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetUserPoolClientSessionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetUserPoolClientSessionConfigurationError:
    def map(self, status_code: int, content: bytes) -> SetUserPoolClientSessionConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_user_pool_client_session_configuration_error_mapper: Final[
    ErrorMapper[SetUserPoolClientSessionConfigurationErrorBody]
] = _SetUserPoolClientSessionConfigurationError()
