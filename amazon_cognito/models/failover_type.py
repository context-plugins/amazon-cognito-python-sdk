from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FailoverType(SdkBaseModel):
    secondary_region: str = Field(alias="SecondaryRegion")
    """The secondary Amazon Web Services Region to use for failover when the primary region becomes unavailable."""

    primary_route53_health_check_id: str = Field(alias="PrimaryRoute53HealthCheckId")
    """The ID of the Amazon Web Services Route53 healthcheck that controls routing. If the healthcheck is healthy,
    traffic will be routed to the primary replica, and if the healthcheck is unhealthy, traffic will be routed to the
    secondary region."""


class FailoverTypeDict(TypedDict):
    secondary_region: str
    primary_route53_health_check_id: str
