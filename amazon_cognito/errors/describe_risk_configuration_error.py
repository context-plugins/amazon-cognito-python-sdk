from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRiskConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRiskConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeRiskConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_risk_configuration_error_mapper: Final[
    ErrorMapper[DescribeRiskConfigurationErrorBody]
] = _DescribeRiskConfigurationError()
