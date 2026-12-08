from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role import RoleOrStr
from .enums.status_amazon_cognito_identity_provider_user_pool_replica_api import (
    StatusAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
)


class UserPoolReplicaType(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The Amazon Web Services Region where the replica is located."""

    status: Optional[StatusAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the replica. CREATING The replica is being created. INACTIVE The replica has been created,
    but is not accepting requests for end-users. Administrator configuration operations are supported. ACTIVE The
    replica is available for both end-user and administrator operations. DELETING The replica is being deleted."""

    role: Optional[RoleOrStr] = Field(default=UNSET, alias="Role")
    """The role of the user pool replica that determines which API operations are enabled. PRIMARY The primary replica
    supports all end user and administrator operations. SECONDARY The secondary replica supports a limited set of end
    user and administrator operations. Generally, only administrator operations that set configurations specific to the
    replica, and only end-user operations that do not create or change attributes of a user are supported."""

    user_pool_arn: Optional[str] = Field(default=UNSET, alias="UserPoolArn")
    """The Amazon Resource Name (ARN) of the replica user pool."""


class UserPoolReplicaTypeDict(TypedDict):
    region_name: NotRequired[str]
    status: NotRequired[StatusAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr]
    role: NotRequired[RoleOrStr]
    user_pool_arn: NotRequired[str]
