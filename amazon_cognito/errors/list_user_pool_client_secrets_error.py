from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListUserPoolClientSecretsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListUserPoolClientSecretsError:
    def map(self, status_code: int, content: bytes) -> ListUserPoolClientSecretsErrorBody:
        match status_code:
            case 400 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_user_pool_client_secrets_error_mapper: Final[
    ErrorMapper[ListUserPoolClientSecretsErrorBody]
] = _ListUserPoolClientSecretsError()
