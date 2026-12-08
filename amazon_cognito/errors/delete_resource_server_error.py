from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteResourceServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteResourceServerError:
    def map(self, status_code: int, content: bytes) -> DeleteResourceServerErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_resource_server_error_mapper: Final[ErrorMapper[DeleteResourceServerErrorBody]] = _DeleteResourceServerError()
