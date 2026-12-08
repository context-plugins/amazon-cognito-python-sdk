from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetIdentityProviderByIdentifierErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetIdentityProviderByIdentifierError:
    def map(self, status_code: int, content: bytes) -> GetIdentityProviderByIdentifierErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_identity_provider_by_identifier_error_mapper: Final[
    ErrorMapper[GetIdentityProviderByIdentifierErrorBody]
] = _GetIdentityProviderByIdentifierError()
