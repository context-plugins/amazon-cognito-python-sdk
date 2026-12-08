from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminListDevicesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminListDevicesError:
    def map(self, status_code: int, content: bytes) -> AdminListDevicesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_list_devices_error_mapper: Final[ErrorMapper[AdminListDevicesErrorBody]] = _AdminListDevicesError()
