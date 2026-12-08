from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetUserPoolMfaConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetUserPoolMfaConfigError:
    def map(self, status_code: int, content: bytes) -> SetUserPoolMfaConfigErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_user_pool_mfa_config_error_mapper: Final[ErrorMapper[SetUserPoolMfaConfigErrorBody]] = _SetUserPoolMfaConfigError()
