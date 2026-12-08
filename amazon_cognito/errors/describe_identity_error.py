from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeIdentityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeIdentityError:
    def map(self, status_code: int, content: bytes) -> DescribeIdentityErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_identity_error_mapper: Final[ErrorMapper[DescribeIdentityErrorBody]] = _DescribeIdentityError()
