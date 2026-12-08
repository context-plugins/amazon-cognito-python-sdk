from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetIdentityPoolRolesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetIdentityPoolRolesError:
    def map(self, status_code: int, content: bytes) -> SetIdentityPoolRolesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_identity_pool_roles_error_mapper: Final[ErrorMapper[SetIdentityPoolRolesErrorBody]] = _SetIdentityPoolRolesError()
