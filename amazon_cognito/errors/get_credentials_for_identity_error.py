from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCredentialsForIdentityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCredentialsForIdentityError:
    def map(self, status_code: int, content: bytes) -> GetCredentialsForIdentityErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_credentials_for_identity_error_mapper: Final[
    ErrorMapper[GetCredentialsForIdentityErrorBody]
] = _GetCredentialsForIdentityError()
