from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartUserImportJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartUserImportJobError:
    def map(self, status_code: int, content: bytes) -> StartUserImportJobErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_user_import_job_error_mapper: Final[ErrorMapper[StartUserImportJobErrorBody]] = _StartUserImportJobError()
