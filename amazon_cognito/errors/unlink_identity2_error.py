from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnlinkIdentity2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnlinkIdentity2Error:
    def map(self, status_code: int, content: bytes) -> UnlinkIdentity2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unlink_identity2_error_mapper: Final[ErrorMapper[UnlinkIdentity2ErrorBody]] = _UnlinkIdentity2Error()
