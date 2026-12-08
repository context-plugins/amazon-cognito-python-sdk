from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeUserPoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeUserPoolError:
    def map(self, status_code: int, content: bytes) -> DescribeUserPoolErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_user_pool_error_mapper: Final[ErrorMapper[DescribeUserPoolErrorBody]] = _DescribeUserPoolError()
