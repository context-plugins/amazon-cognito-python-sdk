from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RiskExceptionConfigurationType(SdkBaseModel):
    blocked_ip_range_list: Optional[list[str]] = Field(default=UNSET, alias="BlockedIPRangeList")
    """An always-block IP address list. Overrides the risk decision and always blocks authentication requests. This
    parameter is displayed and set in CIDR notation."""

    skipped_ip_range_list: Optional[list[str]] = Field(default=UNSET, alias="SkippedIPRangeList")
    """An always-allow IP address list. Risk detection isn't performed on the IP addresses in this range list. This
    parameter is displayed and set in CIDR notation."""


class RiskExceptionConfigurationTypeDict(TypedDict):
    blocked_ip_range_list: NotRequired[list[str]]
    skipped_ip_range_list: NotRequired[list[str]]
