from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteUserPoolClientSecretErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteUserPoolClientSecretError:
    def map(self, status_code: int, content: bytes) -> DeleteUserPoolClientSecretErrorBody:
        match status_code:
            case 400 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_user_pool_client_secret_error_mapper: Final[
    ErrorMapper[DeleteUserPoolClientSecretErrorBody]
] = _DeleteUserPoolClientSecretError()
