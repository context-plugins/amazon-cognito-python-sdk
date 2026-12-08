from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSigningCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSigningCertificateError:
    def map(self, status_code: int, content: bytes) -> GetSigningCertificateErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_signing_certificate_error_mapper: Final[ErrorMapper[GetSigningCertificateErrorBody]] = _GetSigningCertificateError()
