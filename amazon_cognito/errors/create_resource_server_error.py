from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateResourceServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateResourceServerError:
    def map(self, status_code: int, content: bytes) -> CreateResourceServerErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_resource_server_error_mapper: Final[ErrorMapper[CreateResourceServerErrorBody]] = _CreateResourceServerError()
