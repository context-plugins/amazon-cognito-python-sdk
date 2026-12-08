from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminLinkProviderForUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminLinkProviderForUserError:
    def map(self, status_code: int, content: bytes) -> AdminLinkProviderForUserErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_link_provider_for_user_error_mapper: Final[
    ErrorMapper[AdminLinkProviderForUserErrorBody]
] = _AdminLinkProviderForUserError()
