from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetProvisionedLimitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetProvisionedLimitError:
    def map(self, status_code: int, content: bytes) -> GetProvisionedLimitErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_provisioned_limit_error_mapper: Final[ErrorMapper[GetProvisionedLimitErrorBody]] = _GetProvisionedLimitError()
