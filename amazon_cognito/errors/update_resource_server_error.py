from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateResourceServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateResourceServerError:
    def map(self, status_code: int, content: bytes) -> UpdateResourceServerErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_resource_server_error_mapper: Final[ErrorMapper[UpdateResourceServerErrorBody]] = _UpdateResourceServerError()
