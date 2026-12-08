from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_domain_config_type import CustomDomainConfigType, CustomDomainConfigTypeDict
from .routing_type import RoutingType, RoutingTypeDict


class CreateUserPoolDomainRequest(SdkBaseModel):
    domain: str = Field(alias="Domain")
    """The domain string. For custom domains, this is the fully-qualified domain name, such as auth.example.com. For
    prefix domains, this is the prefix alone, such as myprefix. A prefix value of myprefix for a user pool in the
    us-east-1 Region results in a domain of myprefix.auth.us-east-1.amazoncognito.com."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to add a domain."""

    managed_login_version: Optional[int] = Field(default=UNSET, alias="ManagedLoginVersion")
    """The version of managed login branding that you want to apply to your domain. A value of 1 indicates hosted UI
    (classic) and a version of 2 indicates managed login. Managed login requires that your user pool be configured for
    any feature plan other than Lite. A ManagedLoginVersion value of 2 does not activate managed login pages for your
    app client. When you create an app client programmatically, your app client has no branding style. To use managed
    login, create a branding style using the CreateManagedLoginBranding operation. When you use the console, Amazon
    Cognito assigns a default branding"""

    custom_domain_config: Optional[CustomDomainConfigType] = Field(default=UNSET, alias="CustomDomainConfig")
    routing: Optional[RoutingType] = Field(default=UNSET, alias="Routing")


class CreateUserPoolDomainRequestDict(TypedDict):
    domain: str
    user_pool_id: str
    managed_login_version: NotRequired[int]
    custom_domain_config: NotRequired[CustomDomainConfigTypeDict]
    routing: NotRequired[RoutingTypeDict]
