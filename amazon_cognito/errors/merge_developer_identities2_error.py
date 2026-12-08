from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MergeDeveloperIdentities2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MergeDeveloperIdentities2Error:
    def map(self, status_code: int, content: bytes) -> MergeDeveloperIdentities2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


merge_developer_identities2_error_mapper: Final[
    ErrorMapper[MergeDeveloperIdentities2ErrorBody]
] = _MergeDeveloperIdentities2Error()
