from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateUserImportJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateUserImportJobError:
    def map(self, status_code: int, content: bytes) -> CreateUserImportJobErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_user_import_job_error_mapper: Final[ErrorMapper[CreateUserImportJobErrorBody]] = _CreateUserImportJobError()
