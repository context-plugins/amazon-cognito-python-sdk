from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ForgetDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ForgetDeviceError:
    def map(self, status_code: int, content: bytes) -> ForgetDeviceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


forget_device_error_mapper: Final[ErrorMapper[ForgetDeviceErrorBody]] = _ForgetDeviceError()
