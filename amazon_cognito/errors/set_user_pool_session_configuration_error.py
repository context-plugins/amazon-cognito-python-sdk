from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetUserPoolSessionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetUserPoolSessionConfigurationError:
    def map(self, status_code: int, content: bytes) -> SetUserPoolSessionConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_user_pool_session_configuration_error_mapper: Final[
    ErrorMapper[SetUserPoolSessionConfigurationErrorBody]
] = _SetUserPoolSessionConfigurationError()
