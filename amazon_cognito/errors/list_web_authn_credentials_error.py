from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListWebAuthnCredentialsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListWebAuthnCredentialsError:
    def map(self, status_code: int, content: bytes) -> ListWebAuthnCredentialsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_web_authn_credentials_error_mapper: Final[
    ErrorMapper[ListWebAuthnCredentialsErrorBody]
] = _ListWebAuthnCredentialsError()
