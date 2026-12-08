from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetLogDeliveryConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetLogDeliveryConfigurationError:
    def map(self, status_code: int, content: bytes) -> SetLogDeliveryConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_log_delivery_configuration_error_mapper: Final[
    ErrorMapper[SetLogDeliveryConfigurationErrorBody]
] = _SetLogDeliveryConfigurationError()
