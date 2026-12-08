from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnlinkIdentityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnlinkIdentityError:
    def map(self, status_code: int, content: bytes) -> UnlinkIdentityErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unlink_identity_error_mapper: Final[ErrorMapper[UnlinkIdentityErrorBody]] = _UnlinkIdentityError()
