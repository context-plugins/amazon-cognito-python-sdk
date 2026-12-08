from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminListDevices2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminListDevices2Error:
    def map(self, status_code: int, content: bytes) -> AdminListDevices2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_list_devices2_error_mapper: Final[ErrorMapper[AdminListDevices2ErrorBody]] = _AdminListDevices2Error()
