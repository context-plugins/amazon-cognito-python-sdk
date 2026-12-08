from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_type import RoutingType, RoutingTypeDict


class CreateUserPoolDomainResponse(SdkBaseModel):
    managed_login_version: Optional[int] = Field(default=UNSET, alias="ManagedLoginVersion")
    """The version of managed login branding applied your domain. A value of 1 indicates hosted UI (classic) and a
    version of 2 indicates managed login."""

    cloud_front_domain: Optional[str] = Field(default=UNSET, alias="CloudFrontDomain")
    """The fully-qualified domain name (FQDN) of the Amazon CloudFront distribution that hosts your managed login or
    classic hosted UI pages. Your domain-name authority must have an alias record that points requests for your custom
    domain to this FQDN. Amazon Cognito returns this value if you set a custom domain with CustomDomainConfig. If you
    set an Amazon Cognito prefix domain, this parameter returns null."""

    routing: Optional[RoutingType] = Field(default=UNSET, alias="Routing")


class CreateUserPoolDomainResponseDict(TypedDict):
    managed_login_version: NotRequired[int]
    cloud_front_domain: NotRequired[str]
    routing: NotRequired[RoutingTypeDict]
