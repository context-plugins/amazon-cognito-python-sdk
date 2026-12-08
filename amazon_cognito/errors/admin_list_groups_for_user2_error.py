from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminListGroupsForUser2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminListGroupsForUser2Error:
    def map(self, status_code: int, content: bytes) -> AdminListGroupsForUser2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_list_groups_for_user2_error_mapper: Final[
    ErrorMapper[AdminListGroupsForUser2ErrorBody]
] = _AdminListGroupsForUser2Error()
