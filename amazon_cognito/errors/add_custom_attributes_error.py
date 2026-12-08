from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddCustomAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddCustomAttributesError:
    def map(self, status_code: int, content: bytes) -> AddCustomAttributesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_custom_attributes_error_mapper: Final[ErrorMapper[AddCustomAttributesErrorBody]] = _AddCustomAttributesError()
