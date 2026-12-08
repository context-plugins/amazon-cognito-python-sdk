from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeManagedLoginBrandingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeManagedLoginBrandingError:
    def map(self, status_code: int, content: bytes) -> DescribeManagedLoginBrandingErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_managed_login_branding_error_mapper: Final[
    ErrorMapper[DescribeManagedLoginBrandingErrorBody]
] = _DescribeManagedLoginBrandingError()
