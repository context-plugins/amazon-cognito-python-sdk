from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminUpdateDeviceStatus2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminUpdateDeviceStatus2Error:
    def map(self, status_code: int, content: bytes) -> AdminUpdateDeviceStatus2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_update_device_status2_error_mapper: Final[
    ErrorMapper[AdminUpdateDeviceStatus2ErrorBody]
] = _AdminUpdateDeviceStatus2Error()
