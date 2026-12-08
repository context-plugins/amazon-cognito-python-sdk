from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminForgetDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminForgetDeviceError:
    def map(self, status_code: int, content: bytes) -> AdminForgetDeviceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_forget_device_error_mapper: Final[ErrorMapper[AdminForgetDeviceErrorBody]] = _AdminForgetDeviceError()
