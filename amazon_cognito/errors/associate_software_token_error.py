from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateSoftwareTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateSoftwareTokenError:
    def map(self, status_code: int, content: bytes) -> AssociateSoftwareTokenErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_software_token_error_mapper: Final[
    ErrorMapper[AssociateSoftwareTokenErrorBody]
] = _AssociateSoftwareTokenError()
