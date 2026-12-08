from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminRemoveUserFromGroup2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminRemoveUserFromGroup2Error:
    def map(self, status_code: int, content: bytes) -> AdminRemoveUserFromGroup2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_remove_user_from_group2_error_mapper: Final[
    ErrorMapper[AdminRemoveUserFromGroup2ErrorBody]
] = _AdminRemoveUserFromGroup2Error()
