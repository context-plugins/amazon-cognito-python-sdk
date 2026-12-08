from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminForgetDevice2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminForgetDevice2Error:
    def map(self, status_code: int, content: bytes) -> AdminForgetDevice2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_forget_device2_error_mapper: Final[ErrorMapper[AdminForgetDevice2ErrorBody]] = _AdminForgetDevice2Error()
