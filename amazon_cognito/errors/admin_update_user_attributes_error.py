from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AdminUpdateUserAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AdminUpdateUserAttributesError:
    def map(self, status_code: int, content: bytes) -> AdminUpdateUserAttributesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


admin_update_user_attributes_error_mapper: Final[
    ErrorMapper[AdminUpdateUserAttributesErrorBody]
] = _AdminUpdateUserAttributesError()
