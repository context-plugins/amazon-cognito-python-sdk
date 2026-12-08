from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDeviceStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDeviceStatusError:
    def map(self, status_code: int, content: bytes) -> UpdateDeviceStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_device_status_error_mapper: Final[ErrorMapper[UpdateDeviceStatusErrorBody]] = _UpdateDeviceStatusError()
