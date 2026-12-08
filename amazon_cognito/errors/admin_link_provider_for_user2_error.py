from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminLinkProviderForUser2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminLinkProviderForUser2Error:
    def map(self, status_code: int, content: bytes) -> AdminLinkProviderForUser2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_link_provider_for_user2_error_mapper: Final[
    ErrorMapper[AdminLinkProviderForUser2ErrorBody]
] = _AdminLinkProviderForUser2Error()
