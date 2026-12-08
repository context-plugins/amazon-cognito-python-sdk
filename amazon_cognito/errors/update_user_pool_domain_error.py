from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateUserPoolDomainErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateUserPoolDomainError:
    def map(self, status_code: int, content: bytes) -> UpdateUserPoolDomainErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_user_pool_domain_error_mapper: Final[ErrorMapper[UpdateUserPoolDomainErrorBody]] = _UpdateUserPoolDomainError()
