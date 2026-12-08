from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminDisableProviderForUser2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminDisableProviderForUser2Error:
    def map(self, status_code: int, content: bytes) -> AdminDisableProviderForUser2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_disable_provider_for_user2_error_mapper: Final[
    ErrorMapper[AdminDisableProviderForUser2ErrorBody]
] = _AdminDisableProviderForUser2Error()
