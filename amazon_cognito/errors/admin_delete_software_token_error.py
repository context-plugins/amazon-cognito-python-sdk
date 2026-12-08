from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminDeleteSoftwareTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminDeleteSoftwareTokenError:
    def map(self, status_code: int, content: bytes) -> AdminDeleteSoftwareTokenErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_delete_software_token_error_mapper: Final[
    ErrorMapper[AdminDeleteSoftwareTokenErrorBody]
] = _AdminDeleteSoftwareTokenError()
