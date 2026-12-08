from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminGetUserAuthFactorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminGetUserAuthFactorsError:
    def map(self, status_code: int, content: bytes) -> AdminGetUserAuthFactorsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_get_user_auth_factors_error_mapper: Final[
    ErrorMapper[AdminGetUserAuthFactorsErrorBody]
] = _AdminGetUserAuthFactorsError()
