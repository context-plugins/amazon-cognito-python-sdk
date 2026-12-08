from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifySoftwareTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifySoftwareTokenError:
    def map(self, status_code: int, content: bytes) -> VerifySoftwareTokenErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_software_token_error_mapper: Final[ErrorMapper[VerifySoftwareTokenErrorBody]] = _VerifySoftwareTokenError()
