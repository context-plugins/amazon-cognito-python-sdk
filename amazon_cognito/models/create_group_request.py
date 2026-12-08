from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGroupRequest(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """A name for the group. This name must be unique in your user pool."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to create a user group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the group that you're creating."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) for the IAM role that you want to associate with the group. A group role primarily
    declares a preferred role for the credentials that you get from an identity pool. Amazon Cognito ID tokens have a
    cognito:preferred_role claim that presents the highest-precedence group that a user belongs to. Both ID and access
    tokens also contain a cognito:groups claim that list all the groups that a user is a member of."""

    precedence: Optional[int] = Field(default=UNSET, alias="Precedence")
    """A non-negative integer value that specifies the precedence of this group relative to the other groups that a user
    can belong to in the user pool. Zero is the highest precedence value. Groups with lower Precedence values take
    precedence over groups with higher or null Precedence values. If a user belongs to two or more groups, it is the
    group with the lowest precedence value whose role ARN is given in the user's tokens for the cognito:roles and
    cognito:preferred_role claims. Two groups can have the same Precedence value. If this happens, neither group takes
    precedence over the other. If two gro"""


class CreateGroupRequestDict(TypedDict):
    group_name: str
    user_pool_id: str
    description: NotRequired[str]
    role_arn: NotRequired[str]
    precedence: NotRequired[int]
