from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_domain_config_type import CustomDomainConfigType, CustomDomainConfigTypeDict
from .enums.status_domain_description_type import StatusDomainDescriptionTypeOrStr
from .routing_type import RoutingType, RoutingTypeDict


class DomainDescriptionType(SdkBaseModel):
    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that the domain is attached to."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="AWSAccountId")
    """The Amazon Web Services account that you created the user pool in."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain string. For custom domains, this is the fully-qualified domain name, such as auth.example.com. For
    Amazon Cognito prefix domains, this is the prefix alone, such as auth."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The Amazon S3 bucket where the static files for this domain are stored."""

    cloud_front_distribution: Optional[str] = Field(default=UNSET, alias="CloudFrontDistribution")
    """The Amazon CloudFront endpoint that hosts your custom domain."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The app version."""

    status: Optional[StatusDomainDescriptionTypeOrStr] = Field(default=UNSET, alias="Status")
    """The domain status."""

    custom_domain_config: Optional[CustomDomainConfigType] = Field(default=UNSET, alias="CustomDomainConfig")
    managed_login_version: Optional[int] = Field(default=UNSET, alias="ManagedLoginVersion")
    """The version of managed login branding that you want to apply to your domain. A value of 1 indicates hosted UI
    (classic) branding and a version of 2 indicates managed login branding. Managed login requires that your user pool
    be configured for any feature plan other than Lite."""

    routing: Optional[RoutingType] = Field(default=UNSET, alias="Routing")


class DomainDescriptionTypeDict(TypedDict):
    user_pool_id: NotRequired[str]
    aws_account_id: NotRequired[str]
    domain: NotRequired[str]
    s3_bucket: NotRequired[str]
    cloud_front_distribution: NotRequired[str]
    version: NotRequired[str]
    status: NotRequired[StatusDomainDescriptionTypeOrStr]
    custom_domain_config: NotRequired[CustomDomainConfigTypeDict]
    managed_login_version: NotRequired[int]
    routing: NotRequired[RoutingTypeDict]
