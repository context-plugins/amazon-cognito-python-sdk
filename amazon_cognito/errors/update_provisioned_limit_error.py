from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateProvisionedLimitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateProvisionedLimitError:
    def map(self, status_code: int, content: bytes) -> UpdateProvisionedLimitErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_provisioned_limit_error_mapper: Final[
    ErrorMapper[UpdateProvisionedLimitErrorBody]
] = _UpdateProvisionedLimitError()
