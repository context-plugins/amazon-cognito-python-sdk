from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_domain_config_type import CustomDomainConfigType, CustomDomainConfigTypeDict
from .routing_type import RoutingType, RoutingTypeDict


class UpdateUserPoolDomainRequest(SdkBaseModel):
    domain: str = Field(alias="Domain")
    """The name of the domain that you want to update. For custom domains, this is the fully-qualified domain name, for
    example auth.example.com. For prefix domains, this is the prefix alone, such as myprefix."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that is associated with the domain you're updating."""

    managed_login_version: Optional[int] = Field(default=UNSET, alias="ManagedLoginVersion")
    """A version number that indicates the state of managed login for your domain. Version 1 is hosted UI (classic).
    Version 2 is the newer managed login with the branding editor. For more information, see Managed login."""

    custom_domain_config: Optional[CustomDomainConfigType] = Field(default=UNSET, alias="CustomDomainConfig")
    routing: Optional[RoutingType] = Field(default=UNSET, alias="Routing")


class UpdateUserPoolDomainRequestDict(TypedDict):
    domain: str
    user_pool_id: str
    managed_login_version: NotRequired[int]
    custom_domain_config: NotRequired[CustomDomainConfigTypeDict]
    routing: NotRequired[RoutingTypeDict]
