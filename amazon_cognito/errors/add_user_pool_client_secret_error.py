from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddUserPoolClientSecretErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddUserPoolClientSecretError:
    def map(self, status_code: int, content: bytes) -> AddUserPoolClientSecretErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_user_pool_client_secret_error_mapper: Final[
    ErrorMapper[AddUserPoolClientSecretErrorBody]
] = _AddUserPoolClientSecretError()
