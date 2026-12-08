from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteWebAuthnCredentialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteWebAuthnCredentialError:
    def map(self, status_code: int, content: bytes) -> DeleteWebAuthnCredentialErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_web_authn_credential_error_mapper: Final[
    ErrorMapper[DeleteWebAuthnCredentialErrorBody]
] = _DeleteWebAuthnCredentialError()
