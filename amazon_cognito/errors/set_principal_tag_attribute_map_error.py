from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetPrincipalTagAttributeMapErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetPrincipalTagAttributeMapError:
    def map(self, status_code: int, content: bytes) -> SetPrincipalTagAttributeMapErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_principal_tag_attribute_map_error_mapper: Final[
    ErrorMapper[SetPrincipalTagAttributeMapErrorBody]
] = _SetPrincipalTagAttributeMapError()
