from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfirmDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfirmDeviceError:
    def map(self, status_code: int, content: bytes) -> ConfirmDeviceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


confirm_device_error_mapper: Final[ErrorMapper[ConfirmDeviceErrorBody]] = _ConfirmDeviceError()
