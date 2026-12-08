from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateGroupRequest(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the group that you want to update."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the group you want to update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description of the existing group."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role that you want to associate with the group. The role assignment
    contributes to the cognito:roles and cognito:preferred_role claims in group members' tokens."""

    precedence: Optional[int] = Field(default=UNSET, alias="Precedence")
    """A non-negative integer value that specifies the precedence of this group relative to the other groups that a user
    can belong to in the user pool. Zero is the highest precedence value. Groups with lower Precedence values take
    precedence over groups with higher or null Precedence values. If a user belongs to two or more groups, it is the
    group with the lowest precedence value whose role ARN is given in the user's tokens for the cognito:roles and
    cognito:preferred_role claims. Two groups can have the same Precedence value. If this happens, neither group takes
    precedence over the other. If two gro"""


class UpdateGroupRequestDict(TypedDict):
    group_name: str
    user_pool_id: str
    description: NotRequired[str]
    role_arn: NotRequired[str]
    precedence: NotRequired[int]
