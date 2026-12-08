from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnlinkDeveloperIdentityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnlinkDeveloperIdentityError:
    def map(self, status_code: int, content: bytes) -> UnlinkDeveloperIdentityErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unlink_developer_identity_error_mapper: Final[
    ErrorMapper[UnlinkDeveloperIdentityErrorBody]
] = _UnlinkDeveloperIdentityError()
