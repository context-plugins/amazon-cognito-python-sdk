from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogDeliveryConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogDeliveryConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetLogDeliveryConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_delivery_configuration_error_mapper: Final[
    ErrorMapper[GetLogDeliveryConfigurationErrorBody]
] = _GetLogDeliveryConfigurationError()
