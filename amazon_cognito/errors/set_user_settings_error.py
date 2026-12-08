from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetUserSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetUserSettingsError:
    def map(self, status_code: int, content: bytes) -> SetUserSettingsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_user_settings_error_mapper: Final[ErrorMapper[SetUserSettingsErrorBody]] = _SetUserSettingsError()
