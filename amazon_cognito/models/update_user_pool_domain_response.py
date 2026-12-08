from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_type import RoutingType, RoutingTypeDict


class UpdateUserPoolDomainResponse(SdkBaseModel):
    managed_login_version: Optional[int] = Field(default=UNSET, alias="ManagedLoginVersion")
    """A version number that indicates the state of managed login for your domain. Version 1 is hosted UI (classic).
    Version 2 is the newer managed login with the branding editor. For more information, see Managed login."""

    cloud_front_domain: Optional[str] = Field(default=UNSET, alias="CloudFrontDomain")
    """The fully-qualified domain name (FQDN) of the Amazon CloudFront distribution that hosts your managed login or
    classic hosted UI pages. You domain-name authority must have an alias record that points requests for your custom
    domain to this FQDN. Amazon Cognito returns this value if you set a custom domain with CustomDomainConfig. If you
    set an Amazon Cognito prefix domain, this operation returns a blank response."""

    routing: Optional[RoutingType] = Field(default=UNSET, alias="Routing")


class UpdateUserPoolDomainResponseDict(TypedDict):
    managed_login_version: NotRequired[int]
    cloud_front_domain: NotRequired[str]
    routing: NotRequired[RoutingTypeDict]
