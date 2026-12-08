from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyUserAttributeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyUserAttributeError:
    def map(self, status_code: int, content: bytes) -> VerifyUserAttributeErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_user_attribute_error_mapper: Final[ErrorMapper[VerifyUserAttributeErrorBody]] = _VerifyUserAttributeError()
