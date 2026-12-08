from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateManagedLoginBrandingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateManagedLoginBrandingError:
    def map(self, status_code: int, content: bytes) -> CreateManagedLoginBrandingErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_managed_login_branding_error_mapper: Final[
    ErrorMapper[CreateManagedLoginBrandingErrorBody]
] = _CreateManagedLoginBrandingError()
